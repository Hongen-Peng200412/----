"""在 9WUP 原生分子视图的 2:1 框内嵌入对应的正式 ChimeraX 会话导出图。"""

from copy import copy, deepcopy
from pathlib import Path
from zipfile import ZipFile

from lxml import etree as E
from PIL import Image

from TOOLS.ppt.deck import xml_bytes

P = "http://schemas.openxmlformats.org/presentationml/2006/main"
A = "http://schemas.openxmlformats.org/drawingml/2006/main"
R = "http://schemas.openxmlformats.org/officeDocument/2006/relationships"
REL = "http://schemas.openxmlformats.org/package/2006/relationships"
CT = "http://schemas.openxmlformats.org/package/2006/content-types"
NS = {"p": P, "a": A}


def insert_chimerax_views(native: Path, exports: Path, output: Path):
    """在第一页的 g/h/i 原生组中替换分子形状。每个 PNG 绑定自身会话，沿用 280×140 视图的组内坐标。"""
    # 三图来自本项目 9WUP 正式 CXS 的原生命令导出。科学材料包括 /storage/penghongen/AdaLigand/Ori_Data/parse/9wup/receptor_tokens.npz 及三种方法原排名结果，详见本图 trace.md。
    slide_part = "ppt/slides/slide1.xml"
    rel_part = "ppt/slides/_rels/slide1.xml.rels"
    staged = output.with_suffix(".media-staging.pptx")
    try:
        with ZipFile(native) as source:
            slide = E.fromstring(source.read(slide_part))
            relations = E.fromstring(source.read(rel_part))
            types = E.fromstring(source.read("[Content_Types].xml"))
            replacements = {}
            if not types.xpath("./ct:Default[@Extension='png']", namespaces={"ct": CT}):
                E.SubElement(types, f"{{{CT}}}Default", Extension="png", ContentType="image/png")
                replacements["[Content_Types].xml"] = xml_bytes(types)
            for panel, method in zip("ghi", ("official", "tuned", "build")):
                group_name = f"9WUP-reused/{method}"
                group, = slide.xpath("./p:cSld/p:spTree/p:grpSp[p:nvGrpSpPr/p:cNvPr[@name=$name]]", namespaces=NS, name=group_name)
                molecular = group.xpath("./p:sp[starts-with(p:nvSpPr/p:cNvPr/@name, $prefix)]", namespaces=NS, prefix=f"{group_name}/9wup_2_{method}_")
                frame, = [s for s in molecular if s.find("p:nvSpPr/p:cNvPr", NS).get("name").endswith("_Receptor")]
                transform = deepcopy(frame.find("p:spPr/a:xfrm", NS))
                width, height = (int(transform.find("a:ext", NS).get(k)) for k in ("cx", "cy"))
                image_file = exports / (panel + ".png")
                with Image.open(image_file) as png:
                    if png.format != "PNG" or png.width * height != png.height * width:
                        raise ValueError(f"{panel} 的整图导出长宽比与分子框不一致")
                target = f"../media/9wup-fad-{panel}.png"
                relation_id = f"rId9wup{panel}"
                media_part = "ppt/media/" + target.split("/")[-1]
                if relation_id in {r.get("Id") for r in relations} or media_part in source.namelist():
                    raise ValueError(f"{panel} 的图片关系或媒体名已存在")
                E.SubElement(relations, f"{{{REL}}}Relationship", Id=relation_id, Type=R + "/image", Target=target)
                replacements[media_part] = image_file.read_bytes()
                picture = E.Element(f"{{{P}}}pic")
                properties = E.SubElement(picture, f"{{{P}}}nvPicPr")
                shape_id = frame.find("p:nvSpPr/p:cNvPr", NS).get("id")
                E.SubElement(properties, f"{{{P}}}cNvPr", id=shape_id, name=f"{group_name}/ChimeraX-{panel}")
                locks = E.SubElement(properties, f"{{{P}}}cNvPicPr")
                E.SubElement(locks, f"{{{A}}}picLocks", noChangeAspect="1")
                E.SubElement(properties, f"{{{P}}}nvPr")
                fill = E.SubElement(picture, f"{{{P}}}blipFill")
                E.SubElement(fill, f"{{{A}}}blip", {f"{{{R}}}embed": relation_id})
                stretch = E.SubElement(fill, f"{{{A}}}stretch")
                E.SubElement(stretch, f"{{{A}}}fillRect")
                sp = E.SubElement(picture, f"{{{P}}}spPr")
                sp.append(transform)
                geom = E.SubElement(sp, f"{{{A}}}prstGeom", prst="rect")
                E.SubElement(geom, f"{{{A}}}avLst")
                group.insert(group.index(molecular[0]), picture)
                for shape in molecular:
                    group.remove(shape)
            replacements[slide_part] = xml_bytes(slide)
            replacements[rel_part] = xml_bytes(relations)
            with ZipFile(staged, "w") as new:
                new.comment = source.comment
                for info in source.infolist():
                    payload = replacements.pop(info.filename, None)
                    new.writestr(copy(info), source.read(info.filename) if payload is None else payload)
                for part, payload in replacements.items():
                    new.writestr(part, payload)
        staged.replace(output)
    finally:
        staged.unlink(missing_ok=True)
