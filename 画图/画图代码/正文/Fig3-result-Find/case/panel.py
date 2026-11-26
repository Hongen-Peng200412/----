"""将 9NVS 作者病例图及三个作者标题加入主图. 作者的七视图布局提供图片、框线、裁切与连接符, 采用的文字格式保存在病例 XML 中."""
from copy import deepcopy
from pathlib import Path
import json
from zipfile import ZIP_DEFLATED, ZipFile
from lxml import etree as E
from TOOLS.ppt.deck import A, P, R, PACKAGE_R, xml_bytes

HERE = Path(__file__).resolve().parent
NS = {"p": P, "a": A, "r": R}


def add_case(package, slide_part):
    """在 Office 部件字典中把作者组接到指定统计页, 使用本页独立的图片关系. 不从图片读取 Dice 或 IoU."""
    slide = E.fromstring(package[slide_part])
    tree = slide.find("p:cSld/p:spTree", NS)
    for title in E.parse(str(HERE / "author-titles.xml")).getroot():
        name = title.find("p:nvSpPr/p:cNvPr", NS).get("name")
        target = tree.xpath("./p:sp[p:nvSpPr/p:cNvPr[@name=$name]]", namespaces=NS, name=name)[0]
        # 作者手动编辑后的文字排版原样保留, 对象 ID 和科学图层仍由本次装配生成.
        target.replace(target.find("p:txBody", NS), deepcopy(title.find("p:txBody", NS)))
        target.replace(target.find("p:spPr", NS), deepcopy(title.find("p:spPr", NS)))
    group = E.parse(str(HERE / "panel-d.xml")).getroot()
    # width/left/top 为 PPT 磅. 组内文本框及连接线继承作者在 panel-d.xml 中保存的位置。
    layout = json.loads((HERE / "layout.json").read_text(encoding="utf-8"))
    transform = group.find("p:grpSpPr/a:xfrm", NS)
    width = round(layout["width_pt"] * 12700)
    transform.find("a:off", NS).attrib.update({"x": str(round(layout["left_pt"] * 12700)), "y": str(round(layout["top_pt"] * 12700))})
    # PowerPoint 单独舍入外框和内部坐标。以作者外框的宽高比缩放，保留原尺寸下的精确高度。
    outer_extent = transform.find("a:ext", NS)
    height = round(width * int(outer_extent.get("cy")) / int(outer_extent.get("cx")))
    outer_extent.attrib.update({"cx": str(width), "cy": str(height)})
    relations_part = slide_part.replace("/slides/", "/slides/_rels/") + ".rels"
    relations = E.fromstring(package[relations_part])
    for blip in group.findall(".//a:blip", NS):
        panel = blip.get(f"{{{R}}}embed")
        filename = "9nvs-" + panel + ".png"
        entry = "ppt/media/" + filename
        relation_id = "rId9nvs" + panel
        E.SubElement(relations, f"{{{PACKAGE_R}}}Relationship", Id=relation_id, Type=R + "/image", Target="../media/" + filename)
        package[entry] = (HERE / (panel + ".png")).read_bytes()
        blip.set(f"{{{R}}}embed", relation_id)
    tree.append(group)
    package[slide_part] = xml_bytes(slide)
    package[relations_part] = xml_bytes(relations)
    types = E.fromstring(package["[Content_Types].xml"])
    if not any(node.get("Extension", "").lower() == "png" for node in types):
        E.SubElement(types, types.tag.replace("Types", "Default"), Extension="png", ContentType="image/png")
        package["[Content_Types].xml"] = xml_bytes(types)


def complete_candidate(candidate):
    """完成单页原生候选, 所有新增图片均由同目录 panel-d.xml 中的媒体名确定."""
    with ZipFile(candidate) as deck:
        package = {name: deck.read(name) for name in deck.namelist()}
    add_case(package, "ppt/slides/slide1.xml")
    with ZipFile(candidate, "w", ZIP_DEFLATED) as deck:
        for name, payload in package.items():
            deck.writestr(name, payload)
