"""核验 9WUP 的 ChimeraX 网线、FAD 大小及视角。reference 和 measure 分别运行。

reference 从给定原生 PPTX 第一页导出 h 的单独密度网，保留作者原始分组、比例和线型。
measure 对照同相机导出的 mesh-only.png、pose-only.png 和 reference-only.png。
所有输出均写入指定的工作目录。原始演示文稿仅以只读方式打开。
"""

import argparse
import json
from pathlib import Path
from tempfile import TemporaryDirectory
from zipfile import ZipFile

from lxml import etree
import numpy as np
from PIL import Image, ImageDraw
from scipy import ndimage
from skimage.morphology import skeletonize


NS = {"p": "http://schemas.openxmlformats.org/presentationml/2006/main",
      "a": "http://schemas.openxmlformats.org/drawingml/2006/main"}
SIZE = (1620, 810)


def coordinates(node, names):
    """从 OOXML 偏移或范围节点按 x、y 顺序读取两个数。"""
    return np.array([int(node.get(name)) for name in names], dtype=np.int64)


def reference(pptx, work):
    """从保留在 BACKUP 的原生页读取 h 的中心线、名义棒宽及 PowerPoint 实际绘制的白底灰网。"""
    import win32com.client

    with TemporaryDirectory(dir=work) as tmp, ZipFile(pptx) as archive:
        tmp = Path(tmp)
        slide_name = "ppt/slides/slide1.xml"
        slide = etree.fromstring(archive.read(slide_name))
        page = etree.fromstring(archive.read("ppt/presentation.xml"))
        size = coordinates(page.find("p:sldSz", NS), ("cx", "cy"))
        tree = slide.find("p:cSld/p:spTree", NS)
        group, = tree.xpath('p:grpSp[p:nvGrpSpPr/p:cNvPr[@name="9WUP-reused/tuned"]]', namespaces=NS)
        shapes = {s.find("p:nvSpPr/p:cNvPr", NS).get("name").split("/")[-1]: s
                  for s in group.findall("p:sp", NS)}
        mesh = shapes["9wup_2_tuned_ExperimentalDensity"]
        pose = shapes["9wup_2_tuned_PredictedLigand_0"]
        frame = mesh.find("p:spPr/a:xfrm", NS)
        origin = coordinates(frame.find("a:off", NS), ("x", "y"))
        span = coordinates(frame.find("a:ext", NS), ("cx", "cy"))
        # 把形状的局部绘图区定位到整页。裁切发生在真正的 PowerPoint 渲染之后。
        xf = group.find("p:grpSpPr/a:xfrm", NS)
        scale = coordinates(xf.find("a:ext", NS), ("cx", "cy")) / coordinates(
            xf.find("a:chExt", NS), ("cx", "cy"))
        frame_xy = coordinates(xf.find("a:off", NS), ("x", "y")) + scale * (
            origin - coordinates(xf.find("a:chOff", NS), ("x", "y")))
        frame_wh = span * scale
        edges = []
        for name, shape in shapes.items():
            if "_ReferenceLigand_" in name:
                path = shape.find("p:spPr/a:custGeom/a:pathLst/a:path", NS)
                xy = [coordinates(pt, ("x", "y")) for pt in path.findall(".//a:pt", NS)]
                edges.append(xy / coordinates(path, ("w", "h")))
        if len(edges) != 58 or any(len(edge) != 2 for edge in edges):
            raise ValueError("参考 FAD 的 58 条原生键与预期不符")
        mesh_width, pose_width = [
            int(shape.find("p:spPr/a:ln", NS).get("w")) / span[0] * SIZE[0]
            for shape in (mesh, pose)]
        for shape in shapes.values():
            if shape is not mesh:
                group.remove(shape)
        for child in list(tree):
            if child is not group and etree.QName(child).localname not in ("nvGrpSpPr", "grpSpPr"):
                tree.remove(child)
        isolated = tmp / "isolated.pptx"
        with ZipFile(isolated, "w") as out:
            for item in archive.infolist():
                out.writestr(item, etree.tostring(slide) if item.filename == slide_name else archive.read(item))
        app = win32com.client.DispatchEx("PowerPoint.Application")
        pres = app.Presentations.Open(str(isolated), ReadOnly=True, Untitled=False, WithWindow=False)
        try:
            slide_png = tmp / "slide.png"
            export_size = np.rint(size * SIZE[0] / frame_wh[0]).astype(int)
            pres.Slides(1).Export(str(slide_png), "PNG", int(export_size[0]), int(export_size[1]))
        finally:
            pres.Close()
        with Image.open(slide_png) as png:
            if tuple(export_size) != png.size:
                raise ValueError(f"PowerPoint 的输出尺寸 {png.size} 与设定 {export_size} 不符")
            pixel_scale = np.array(png.size) / size
            box = np.r_[frame_xy * pixel_scale, (frame_xy + frame_wh) * pixel_scale]
            png.convert("RGB").transform(SIZE, Image.Transform.EXTENT, tuple(box),
                                        Image.Resampling.BICUBIC).save(work / "native-mesh.png")
    data = {"edges": np.array(edges).tolist(), "mesh_width_px": mesh_width, "pose_width_px": pose_width}
    (work / "native-geometry.json").write_text(json.dumps(data), encoding="utf8")


def darkness(path):
    """将同尺寸的白底 RGB 图转换为 0–255 sRGB 明度差；透明底按白色合成。"""
    with Image.open(path) as image:
        if image.size != SIZE:
            raise ValueError(f"{path.name} 应为 {SIZE}，实际为 {image.size}")
        rgba = image.convert("RGBA")
        background = Image.new("RGBA", SIZE, "white")
        rgb = np.asarray(Image.alpha_composite(background, rgba).convert("RGB"), dtype=float)
    return (255.0 - rgb) @ [0.2126, 0.7152, 0.0722]


def cross_sections(gray, nominal_px):
    """在孤立、局部直线的骨架像素量取法向半高全宽。返回中位宽度及有效截面数。"""
    foreground = gray[gray > 1]
    if not foreground.size:
        raise ValueError("线层为空")
    mask = gray > max(1, 0.22 * np.percentile(foreground, 90))
    skeleton = skeletonize(mask)
    neighbors = ndimage.convolve(skeleton.astype("uint8"), np.ones((3, 3), dtype="uint8"))
    radius = max(4, int(round(0.75 * nominal_px)))
    separated = ndimage.distance_transform_edt(~(skeleton & (neighbors != 3))) > radius
    points = np.argwhere(skeleton & separated)
    distances = np.arange(-max(5, 1.8 * nominal_px), max(5, 1.8 * nominal_px), 0.125)
    widths = []
    for y, x in points[::max(1, len(points) // 2000)]:
        local = np.argwhere(skeleton[y-radius:y+radius+1, x-radius:x+radius+1]) - radius
        local = local[np.sum(local**2, axis=1) <= radius**2]
        if len(local) < radius:
            continue
        eigen, basis = np.linalg.eigh(local.T @ local)
        if eigen[1] < 10 * max(1, eigen[0]):
            continue
        ray = np.array([[y], [x]]) + basis[:, :1] * distances
        profile = ndimage.map_coordinates(gray, ray, order=1)
        inner = np.abs(distances) < max(1.5, 0.35 * nominal_px)
        peak = np.max(profile[inner])
        if peak < 2 or max(profile[0], profile[-1]) > 0.12 * peak:
            continue
        above = np.flatnonzero(profile >= peak / 2)
        if not len(above) or np.any(np.diff(above) != 1):
            continue
        a, b = above[0], above[-1]
        left = np.interp(peak/2, profile[a-1:a+1], distances[a-1:a+1])
        right = np.interp(peak/2, profile[b:b+2][::-1], distances[b:b+2][::-1])
        widths.append(right-left)
    if len(widths) < 20:
        raise ValueError(f"独立截面不足，仅 {len(widths)} 条")
    return float(np.median(widths)), len(widths), mask


def measure(work):
    """在固定的三个 FAD 分区测量平均明暗差，在同一输出尺寸测量线宽和参考配体对齐。"""
    data = json.loads((work / "native-geometry.json").read_text(encoding="utf8"))
    edges = np.array(data["edges"])
    bounds = edges.reshape(-1, 2)
    x0, y0 = bounds.min(axis=0)
    x1, y1 = bounds.max(axis=0)
    # 以作者原生参考 FAD 两端为横界，左右环区与中间段取等长；纵向在两端外加 1 Å。
    xbounds = np.rint(np.linspace(x0, x1, 4) * SIZE[0]).astype(int)
    reopened = json.loads((work / "reopening.json").read_text(encoding="utf8"))
    field_height_A = reopened["h"]["field_width_A"] * SIZE[1] / SIZE[0]
    ybounds = np.rint((np.array([y0, y1]) + np.array([-1.0, 1.0]) / field_height_A) * SIZE[1]).astype(int)
    native = darkness(work / "native-mesh.png")
    mesh = darkness(work / "mesh-only.png")
    contrasts = [[float(g[ybounds[0]:ybounds[1], a:b].mean()) for a, b in zip(xbounds[:-1], xbounds[1:])]
                 for g in (native, mesh)]
    contrast_ratio = np.array(contrasts[1]) / contrasts[0]
    mw, nm, _ = cross_sections(mesh, data["mesh_width_px"])
    pw, np_, _ = cross_sections(darkness(work / "pose-only.png"), data["pose_width_px"])
    # 以实际正交视野和重开后的棒半径设定采样范围；最终线宽由渲染横截面测量。
    radii = reopened["h"]["stick_radii_A"]
    nominal_ref = 2 * radii["3"] * SIZE[0] / reopened["h"]["field_width_A"]
    rw, nr, ref_mask = cross_sections(darkness(work / "reference-only.png"), nominal_ref)
    range_x = np.ptp(np.where(ref_mask)[1]) + 1
    # 把轮廓总宽减去棒的全宽，换算为原子中心间的估计跨度。
    span = float((range_x-rw) / SIZE[0])
    lines = Image.new("L", SIZE)
    draw = ImageDraw.Draw(lines)
    for edge in edges * SIZE:
        draw.line([tuple(v) for v in edge], fill=255, width=1)
    native_axis = np.asarray(lines) != 0
    rendered_axis = skeletonize(ref_mask)
    p95 = [float(np.percentile(ndimage.distance_transform_edt(~b)[a], 95))
           for a, b in ((native_axis, rendered_axis), (rendered_axis, native_axis))]
    report = {"frame_size_px": SIZE, "roi_bounds_xy_px": [xbounds.tolist(), ybounds.tolist()],
              "native_contrast_0_255": contrasts[0], "render_contrast_0_255": contrasts[1],
              "contrast_ratio": contrast_ratio.tolist(), "mesh_pose_width_px": [mw, pw],
              "mesh_pose_width_ratio": mw / pw, "reference_width_px": rw,
              "reference_pose_width_ratio": rw / pw, "samples_mesh_pose_ref": [nm, np_, nr],
              "native_nominal_mesh_pose_ratio": data["mesh_width_px"]/data["pose_width_px"],
              "native_ref_center_span": float(x1-x0), "render_ref_center_span_estimate": span,
              "ref_axis_bidirectional_p95_px": p95,
              "passed_contrast_width_span": bool(np.all((.8 <= contrast_ratio) & (contrast_ratio <= 1.2))
                                                  and .14 <= mw/pw <= .22 and .544 <= span <= .564)}
    (work / "visual-qa.json").write_text(json.dumps(report, indent=2), encoding="utf8")
    return report


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    subs = parser.add_subparsers(dest="mode", required=True)
    ref = subs.add_parser("reference")
    ref.add_argument("pptx", type=Path)
    for cmd in (ref, subs.add_parser("measure")):
        cmd.add_argument("work", type=Path)
    args = parser.parse_args()
    if args.mode == "reference":
        args.work.mkdir(exist_ok=True, parents=True)
        reference(args.pptx.resolve(), args.work.resolve())
    else:
        results = measure(args.work)
        print(json.dumps(results, indent=2))
        raise SystemExit(0 if results["passed_contrast_width_span"] else 1)
