"""在 PowerPoint 中登记图册作者, 为每张科学页写入可独立读取的原生批注."""

from datetime import datetime, timezone
from uuid import NAMESPACE_URL, uuid5

from lxml import etree
from pptx.opc.package import Part
from pptx.opc.packuri import PackURI

from TOOLS.ppt.deck import A, M, P, R, set_comment_text, xml_bytes


COMMENT_REL = "http://schemas.microsoft.com/office/2018/10/relationships/"
COMMAND_NS = "http://schemas.microsoft.com/office/powerpoint/2013/main/command"
P14 = "http://schemas.microsoft.com/office/powerpoint/2010/main"


def add_author(deck, identity):
    """沿用论文作者的 Office 身份记录. identity 保存从正式图集读取的作者属性."""
    authors = etree.Element(f"{{{M}}}authorLst", nsmap={"p188": M})
    etree.SubElement(authors, f"{{{M}}}author", attrib=identity)
    part = Part(PackURI("/ppt/authors.xml"), "application/vnd.ms-powerpoint.authors+xml",
                deck.part.package, xml_bytes(authors))
    deck.part.relate_to(part, COMMENT_REL + "authors")


def add_page_comments(slide, stable, author_id, messages):
    """把稳定图名、生产目录和实验原件写入 PowerPoint 的现代批注结构.

    authors.xml 提供 author_id. 各页独立的评论部件保存 messages 中的三条文字和唯一批注 ID.
    页 XML 的 creationId 与 commentRel 将该部分连接到真实 slide_id, 在单页和整册里都可定位.
    """
    comments = etree.Element(f"{{{M}}}cmLst", nsmap={"a": A, "p188": M, "pc": COMMAND_NS})
    # Office 通过页创建编号和图集内的实际页标识定位批注; 单页候选和合册可使用不同的页标识.
    creation = str(uuid5(NAMESPACE_URL, stable).int & 0xFFFFFFFF)
    stamp = datetime.now(timezone.utc).isoformat(timespec="seconds")
    for number, text in enumerate(messages, 1):
        comment_id = "{" + str(uuid5(NAMESPACE_URL, f"{stable}/comment/{number}")).upper() + "}"
        node = etree.SubElement(comments, f"{{{M}}}cm", id=comment_id, authorId=author_id, created=stamp)
        markers = etree.SubElement(node, f"{{{COMMAND_NS}}}sldMkLst")
        etree.SubElement(markers, f"{{{COMMAND_NS}}}docMk")
        etree.SubElement(markers, f"{{{COMMAND_NS}}}sldMk", cId=creation, sldId=str(slide.slide_id))
        etree.SubElement(node, f"{{{M}}}pos", x="0", y="0")
        set_comment_text(node, text)
    part = Part(PackURI(f"/ppt/comments/comment{slide.slide_id}.xml"),
                "application/vnd.ms-powerpoint.comments+xml", slide.part.package, xml_bytes(comments))
    relation = slide.part.relate_to(part, COMMENT_REL + "comments")
    for owner, extension_id, tag, attributes in [
        (slide._element.cSld, "{BB962C8B-B14F-4D97-AF65-F5344CB8AC3E}", f"{{{P14}}}creationId", {"val": creation}),
        (slide._element, "{6950BFC3-D8DA-4A85-94F7-54DA5524770B}", f"{{{M}}}commentRel", {f"{{{R}}}id": relation}),
    ]:
        extensions = etree.SubElement(owner, f"{{{P}}}extLst")
        extension = etree.SubElement(extensions, f"{{{P}}}ext", uri=extension_id)
        etree.SubElement(extension, tag, **attributes)
