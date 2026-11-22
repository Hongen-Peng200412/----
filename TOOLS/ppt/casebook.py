"""将逐图目录声明的原生视图装入 PowerPoint. 只负责版面、备注和批注.

单页使用 --page 和 --build, 合册使用 --order. 若提供 --output, 则写入指定候选地址. 合册索引按阅读顺序列出
相对于该索引的 page.json. 生产目录负责科学选择、渲染、颜色和局部视角.
"""

import argparse
import json
import sys
from pathlib import Path
from tempfile import NamedTemporaryFile

ROOT = Path(__file__).resolve().parents[2]
sys.path.insert(0, str(ROOT))
from TOOLS.runtime.paths import configure_runtime

configure_runtime(ROOT)
from PIL import Image
from pptx import Presentation
from pptx.dml.color import RGBColor
from pptx.enum.shapes import MSO_CONNECTOR, MSO_SHAPE
from pptx.util import Pt

from TOOLS.figure_runner.catalog import trace_comment
from TOOLS.ppt.page_comments import add_author, add_page_comments


def add_label(slide, text, bounds, size, color="253F49", bold=False):
    """把名称放在可编辑文本框中. bounds 是以磅计的左、上、宽、高."""
    frame = slide.shapes.add_textbox(*(Pt(v) for v in bounds)).text_frame
    frame.margin_left = frame.margin_right = frame.margin_top = frame.margin_bottom = 0
    frame.word_wrap = True
    run = frame.paragraphs[0].add_run()
    run.text = text
    run.font.name = "Microsoft YaHei"
    run.font.size = Pt(size)
    run.font.bold = bold
    run.font.color.rgb = RGBColor.from_string(color)


def fit_picture(slide, path, bounds):
    """按原图宽高比完整置入给定矩形, 返回实际图片在页内的四个边界量（磅）."""
    x, y, width, height = bounds
    with Image.open(path) as image:
        px, py = image.size
    scale = min(width / px, height / py)
    w, h = px * scale, py * scale
    actual = (x + (width - w) / 2, y + (height - h) / 2, w, h)
    slide.shapes.add_picture(str(path), *(Pt(v) for v in actual))
    return actual


def outline(slide, bounds):
    """沿源图的像素边界绘制可编辑的空心蓝框."""
    frame = slide.shapes.add_shape(MSO_SHAPE.RECTANGLE, *(Pt(v) for v in bounds))
    frame.fill.background()
    frame.line.color.rgb = RGBColor.from_string("347BB1")
    frame.line.width = Pt(1.15)
    frame.shadow.inherit = False


def add_comparison(slide, pictures, page):
    """把早版全景连到上方局部图, 把比较参照全景连到下方局部图.

    pictures 顺序为左全景、上局部、下局部、右全景. 两张局部图的像素尺寸相同.
    boxes 形状为 (2, 4), 依次给出两张全景中的 (左, 上, 宽, 高), 各项以该幅图宽高归一化.
    """
    left, upper, lower, right = pictures
    with Image.open(upper) as top, Image.open(lower) as bottom:
        if top.size != bottom.size:
            raise ValueError("两张局部视图须使用相同的像素尺寸")
        width = min(303, 212 * top.width / top.height)
        height = width * top.height / top.width
    x = (737 - width) / 2
    middle = 341
    top_box = fit_picture(slide, upper, (x, middle - height, width, height))
    bottom_box = fit_picture(slide, lower, (x, middle, width, height))
    labels = page["panel_labels"]
    # 左全景只连接上图, 右全景只连接下图. 以已绘制的完整图换算边界, 支持不同的纵横比.
    pairs = [(left, 10, labels[0], top_box, 1, 0), (right, 538, labels[3], bottom_box, 0, 1)]
    for position, (picture, px, label, zoom, side, edge) in enumerate(pairs):
        ox, oy, ow, oh = fit_picture(slide, picture, (px, 192, 189, 298))
        bx, by, bw, bh = page["boxes"][position]
        if not (0 <= bx < bx + bw <= 1.000001 and 0 <= by < by + bh <= 1.000001):
            raise ValueError(f"{page['id']} 的全景位点框越界")
        box = (ox + bx * ow, oy + by * oh, bw * ow, bh * oh)
        zx, zy, zw, zh = zoom
        for fraction in (0, 1):
            endpoints = (box[0] + side * box[2], box[1] + fraction * box[3],
                         zx + edge * zw, zy + fraction * zh)
            line = slide.shapes.add_connector(MSO_CONNECTOR.STRAIGHT, *(Pt(v) for v in endpoints))
            line.line.color.rgb = RGBColor.from_string("347BB1")
            line.line.width = Pt(0.9)
            line.shadow.inherit = False
        outline(slide, box)
        role = "早版沉积模型" if position == 0 else page.get("reference_label", "比较参照")
        add_label(slide, role, (px + 2, 105, 187, 26), 14, bold=True)
        add_label(slide, label, (px + 2, 133, 187, 49), 12,
                  "A45324" if position == 0 else "286999")
    outline(slide, top_box)
    outline(slide, bottom_box)
    legend = page.get("legend", "")
    if legend:
        add_label(slide, legend, (19, 565, 702, 30), 12)
    for offset, label in enumerate(labels[1:3]):
        if label:
            add_label(slide, label, (19, 598 + 32 * offset, 702, 32), 12)


def add_evidence_panels(slide, pictures, labels):
    """为逐图指定的证据组成整页; 每幅保留原比例和属于自身的说明文字."""
    columns = 1 if len(pictures) == 1 else 2
    rows = (len(pictures) + columns - 1) // columns
    width, height = 706 / columns, 552 / rows
    for i, (path, label) in enumerate(zip(pictures, labels, strict=True)):
        x, y = 15 + i % columns * width, 88 + i // columns * height
        add_label(slide, label, (x + 3, y, width - 6, 42), 12, bold=True)
        fit_picture(slide, path, (x + 3, y + 42, width - 6, height - 50))


def build_book(pages, destination):
    """按输入顺序组装图集, 成功后将新文件替换到 destination.

    pages 是相对于当前论文工作区定位后的 page.json 路径. 每页的 panels 和 cxs 是仓库相对路径.
    notes_zh 和 notes_en 为双语图注. source_docs 和 evidence 是服务器绝对地址列表,
    分别对应实验说明与实际坐标、体素、评分或姿态原件. 科学表述逐页读入, 排版程序不计算模型指标.
    """
    deck = Presentation()
    deck.slide_width, deck.slide_height = 9359900, 8820150
    author = {"id": "{D3F71A66-0C34-DF1A-5236-FECDBC820DCB}", "name": "Hongen Peng",
              "initials": "HP", "userId": "965de47efeb7ffa5", "providerId": "Windows Live"}
    deck.core_properties.author = deck.core_properties.last_modified_by = author["name"]
    add_author(deck, author)
    for path in pages:
        page = json.loads(path.read_text(encoding="utf-8"))
        directory = path.parent
        entry = json.loads((directory / "figure.json").read_text(encoding="utf-8"))
        if entry["figures"] != [page["id"]] or entry["page"] != path.name:
            raise ValueError(f"页名或输入文件与生产目录声明不符: {directory}")
        folder = directory.relative_to(ROOT / "画图/画图代码").as_posix()
        slide = deck.slides.add_slide(deck.slide_layouts[6])
        add_label(slide, page["title"], (18, 20, 704, 72), 23, bold=True)
        pictures = [ROOT / p for p in page["panels"]]
        if page.get("boxes"):
            add_comparison(slide, pictures, page)
        else:
            add_evidence_panels(slide, pictures, page["panel_labels"])
        slide.notes_slide.notes_text_frame.text = page["notes_zh"] + "\nENGLISH:\n" + page["notes_en"]
        chain = [f"论文备用图 → {entry['pptx']} @@{page['id']} → 画图/画图代码/{folder}/trace.md",
                 "服务器实验说明", *page["source_docs"], "原始数据与模型输出", *page["evidence"]]
        if page.get("metric_comment"):
            chain.append(page["metric_comment"])
        add_page_comments(slide, page["id"], author["id"],
                          ["@@" + page["id"], trace_comment({"folder": folder}), "\n".join(chain)])
    destination.parent.mkdir(parents=True, exist_ok=True)
    # 候选先写入同一文件系统, 全部页和 XML 部件成功写入后才发布.
    with NamedTemporaryFile(dir=destination.parent, suffix=".part", delete=False) as temporary:
        staging = Path(temporary.name)
    try:
        deck.save(staging)
        staging.replace(destination)
    finally:
        staging.unlink(missing_ok=True)


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    source = parser.add_mutually_exclusive_group(required=True)
    source.add_argument("--page", type=Path)
    source.add_argument("--order", type=Path)
    parser.add_argument("--build", type=Path)
    parser.add_argument("--output", type=Path)
    args = parser.parse_args()
    if args.page and args.build:
        build_book([args.page.resolve()], args.build / "candidate.pptx")
    elif args.order and not args.build:
        paths = json.loads(args.order.read_text(encoding="utf-8"))
        pages = [(args.order.parent / p).resolve() for p in paths]
        declared = {json.loads((page.parent / "figure.json").read_text(encoding="utf-8"))["pptx"]
                    for page in pages}
        if len(declared) != 1 or len(set(pages)) != len(pages):
            parser.error("页序必须逐张列出同一本图集的独立生产页")
        target = ROOT / declared.pop()
        output = args.output.resolve() if args.output else target.resolve()
        if output.is_relative_to(ROOT / "画图/PPT") and output != target.resolve():
            parser.error("正式 PPT 目录内只能发布到本册声明的目标")
        if output == target.resolve():
            # 正式图集须包含每个已登记生产目录. 明确给出其它输出路径时允许局部试排.
            folder = args.order.resolve().parent
            registered = {spec.parent / json.loads(spec.read_text(encoding="utf-8"))["page"]
                          for spec in folder.glob("*/figure.json")}
            if set(pages) != registered:
                parser.error("完整图集的页序与分类中的全部生产声明不一致")
        build_book(pages, output)
    else:
        parser.error("单页需要 --page 和 --build，合册需要 --order")
