"""准备 EndNote 临时引文, 并从已保存的 Word 字段回收引文信息.

`prepare_citations` 将 Pandoc 引文换成单独的文本标记. `write_citations` 在 Word 排版完成后写入 EndNote 临时引文、已验证的活引用字段和输出样式. `read_citations` 只修改 Pandoc 的临时 DOCX 副本, 把 Word 当时的实际引文关联到可读的 Markdown 引用键.
"""

from __future__ import annotations

import base64
import copy
import json
import re
import zlib
from pathlib import Path
from zipfile import ZIP_DEFLATED, ZipFile

from lxml import etree


W = "{http://schemas.openxmlformats.org/wordprocessingml/2006/main}"
XML_SPACE = "{http://www.w3.org/XML/1998/namespace}space"
STORIES = re.compile(r"word/(?:document|footnotes|endnotes|header\d+|footer\d+)\.xml")
KEY = re.compile(r"[A-Za-z0-9_][A-Za-z0-9_:.+/\-]*")
TOKEN = re.compile(r"MDCWYWCITATION\d{6}END")
LAYOUT_MARKER = re.compile(r"(?m)^<!-- endnote-layout ([A-Za-z0-9_=-]+) -->\s*$")
FIELD_ATTRIBUTE = "endnote-field"
LEFT_DELIMITER, RIGHT_DELIMITER = "⟦", "⟧"
DEFAULT_LAYOUT = (
    f"<ENLayout><Style>Nature LigandSeek</Style><LeftDelim>{LEFT_DELIMITER}</LeftDelim><RightDelim>{RIGHT_DELIMITER}</RightDelim>"
    "<FontName>Times New Roman</FontName><FontSize>12</FontSize><ReflistTitle>References</ReflistTitle>"
    "<StartingRefnum>1</StartingRefnum><FirstLineIndent>0</FirstLineIndent><HangingIndent>720</HangingIndent>"
    "<LineSpacing>0</LineSpacing><SpaceAfter>0</SpaceAfter><HyperlinksEnabled>0</HyperlinksEnabled>"
    "<HyperlinksVisible>0</HyperlinksVisible><EnableBibliographyCategories>0</EnableBibliographyCategories></ENLayout>"
)


def _pack(value):
    return base64.urlsafe_b64encode(zlib.compress(json.dumps(value, ensure_ascii=False).encode("utf-8"))).decode("ascii")


def _unpack(value):
    return json.loads(zlib.decompress(base64.b64decode(value, altchars=b"-_", validate=True)))


def _xml(value):
    return etree.fromstring(value, parser=etree.XMLParser(resolve_entities=False, no_network=True))


def _text(element, path):
    """读取 EndNote XML 的纯文本字段, 同时兼容 XML 导出时嵌套的 style 节点."""
    found = element.find(path)
    return "" if found is None else "".join(found.itertext())


def _records(path: Path):
    """以 Label 索引 EndNote 导出记录, 保留每条记录所属库和编号."""
    records = {}
    for record in _xml(path.read_bytes()).findall("./records/record"):
        label = _text(record, "label")
        if not label:
            continue
        if label in records:
            raise ValueError(f"EndNote 文献库的 Label 重复：{label}（{path}）")
        records[label] = record
    return records


def _walk(value, transform):
    if isinstance(value, list):
        return [_walk(item, transform) for item in value]
    if isinstance(value, dict):
        replacement = transform(value)
        if replacement is value and "c" in value:
            value["c"] = _walk(value["c"], transform)
        return replacement
    return value


def _document_variables(settings):
    # docVars 在 w:rsids 之前. 保持 Word 设置元素的顺序.
    variables = settings.find(W + "docVars")
    if variables is None:
        variables = etree.Element(W + "docVars")
        later = settings.find(W + "rsids")
        if later is None:
            settings.append(variables)
        else:
            later.addprevious(variables)
    return variables


# ================================================================================================

def prepare_citations(document: dict, library_xml: Path, source_text: str):
    """将 Pandoc 引文换成 Word 写入阶段使用的标记, 并读取 Markdown 中的 EndNote 排版设置.

    返回 `layout` 为 EN.Layout 的 XML 文字, `replacements` 的键为一次编译内的占位符, 值为临时引文文本或该处 Word 原生引文的 w:r XML 列表. 库快照只在遇到普通引用键时读取.
    """
    layout_matches = LAYOUT_MARKER.findall(source_text)
    if len(layout_matches) > 1:
        raise ValueError("Markdown 有多份 EndNote 输出样式设置。")
    layout = _unpack(layout_matches[0]) if layout_matches else DEFAULT_LAYOUT
    layout_xml = _xml(layout.encode("utf-8"))
    if layout_xml.tag != "ENLayout":
        raise ValueError("Markdown 的 EndNote 输出样式设置无效。")
    # EndNote 会扫描 Word 原生公式里的字符, 因此每次编译给临时引文使用专用分隔符.
    for name, value in (("LeftDelim", LEFT_DELIMITER), ("RightDelim", RIGHT_DELIMITER)):
        delimiter = layout_xml.find(name)
        if delimiter is None:
            delimiter = etree.SubElement(layout_xml, name)
        delimiter.text = value
    layout = etree.tostring(layout_xml, encoding="unicode")
    records = None
    replacements = {}

    def plain(inlines):
        text = []
        for node in inlines:
            if node["t"] == "Str":
                text.append(node["c"])
            elif node["t"] in {"Space", "SoftBreak"}:
                text.append(" ")
            else:
                raise ValueError("EndNote 临时引文的前后缀需要使用纯文字。")
        return "".join(text)

    def convert(node):
        nonlocal records
        if node.get("t") == "Span" and FIELD_ATTRIBUTE in dict(node["c"][0][2]):
            children = node["c"][1]
            saved = _unpack(dict(node["c"][0][2])[FIELD_ATTRIBUTE])
            if len(children) != 1 or children[0]["t"] != "Cite":
                raise ValueError("EndNote 字段标记需要包住一组 Markdown 引文。")
            keys = [item["citationId"] for item in children[0]["c"][0]]
            if keys != saved["keys"]:
                raise ValueError(f"修改引用键 {keys} 后，请移除该组的 endnote-field 属性以重新匹配 EndNote 库。")
            replacement = saved["runs"]
        elif node.get("t") == "Cite":
            if records is None:
                if not library_xml.is_file():
                    raise FileNotFoundError(f"找不到 EndNote 导出的全库 XML：{library_xml}")
                records = _records(library_xml)
            cite_text = []
            for cite in node["c"][0]:
                key = cite["citationId"]
                if key not in records:
                    raise ValueError(f"EndNote 全库 XML 中没有引用键 {key}，请核对 EndNote 条目的 Label 并更新 {library_xml}。")
                record = records[key]
                number = _text(record, "rec-number")
                author = _text(record, "contributors/authors/author").partition(",")[0].strip()
                year = _text(record, "dates/year")
                if not number.isdecimal():
                    raise ValueError(f"EndNote 条目 {key} 没有有效的库记录号。")
                prefix = plain(cite["citationPrefix"])
                suffix = plain(cite["citationSuffix"])
                if any(delimiter in prefix + suffix for delimiter in (LEFT_DELIMITER, RIGHT_DELIMITER, ";", "\\", "@")):
                    raise ValueError(f"引文 {key} 的前后缀包含 EndNote 临时引文分隔符，请在 Word 中设置。")
                mode = cite["citationMode"]["t"]
                if mode == "SuppressAuthor":
                    author = ""
                identifying_text = ", ".join(part for part in (author, year) if part)
                temporary = (identifying_text + " " if identifying_text else "") + "#" + number
                if mode == "AuthorInText":
                    temporary += "@@author-year"
                if prefix:
                    temporary = prefix + " \\" + temporary
                if suffix:
                    temporary += " " + suffix
                cite_text.append(temporary)
            replacement = LEFT_DELIMITER + ";".join(cite_text) + RIGHT_DELIMITER
        else:
            return node
        token = f"MDCWYWCITATION{len(replacements) + 1:06d}END"
        replacements[token] = replacement
        return {"t": "Str", "c": token}

    blocks = [node for node in document["blocks"]
              if not (node["t"] == "RawBlock" and node["c"][0] == "html" and LAYOUT_MARKER.fullmatch(node["c"][1]))]
    document["blocks"] = _walk(blocks, convert)
    return layout, replacements


def write_citations(word_path: Path, rewritten_path: Path, layout: str, replacements: dict):
    """在排版完成的 DOCX 内替换引文标记, 并写入 Word EndNote 选项卡使用的 EN.Layout 设置."""
    placed = set()
    with ZipFile(word_path) as original, ZipFile(rewritten_path, "w", ZIP_DEFLATED) as modified:
        for entry in original.infolist():
            payload = original.read(entry)
            if entry.filename == "word/settings.xml":
                settings = _xml(payload)
                variables = _document_variables(settings)
                for child in list(variables):
                    if child.get(W + "name", "").startswith("EN."):
                        variables.remove(child)
                etree.SubElement(variables, W + "docVar", {W + "name": "EN.Layout", W + "val": layout})
                etree.SubElement(variables, W + "docVar", {
                    W + "name": "EN.InstantFormat",
                    W + "val": "<ENInstantFormat><Enabled>1</Enabled><ScanUnformatted>0</ScanUnformatted>"
                    "<ScanChanges>1</ScanChanges><Suspended>0</Suspended></ENInstantFormat>",
                })
                payload = etree.tostring(settings, encoding="UTF-8", xml_declaration=True, standalone=True)
            elif STORIES.fullmatch(entry.filename):
                root = _xml(payload)
                for node in list(root.iter(W + "t")):
                    text = node.text or ""
                    matches = list(TOKEN.finditer(text))
                    if not matches:
                        continue
                    run = node.getparent()
                    if set(child.tag for child in run) - {W + "rPr", W + "t"} or len(run.findall(W + "t")) != 1:
                        raise ValueError("Word 中的 EndNote 标记与其他运行内容共用一个 w:r。")
                    cursor = 0
                    for match in matches:
                        token = match.group()
                        if token in placed or token not in replacements:
                            raise ValueError(f"Word 中的 EndNote 标记重复或未知：{token}")
                        placed.add(token)
                        replacement = replacements[token]
                        content = text[cursor:match.start()]
                        if isinstance(replacement, str):
                            content += replacement
                        if content:
                            clone = copy.deepcopy(run)
                            clone.find(W + "t").text = content
                            clone.find(W + "t").set(XML_SPACE, "preserve")
                            run.addprevious(clone)
                        if isinstance(replacement, list):
                            for saved_xml in replacement:
                                saved_run = _xml(saved_xml.encode("utf-8"))
                                if saved_run.tag != W + "r":
                                    raise ValueError("Markdown 的 EndNote 原生字段必须由 Word 文本运行组成。")
                                run.addprevious(saved_run)
                        cursor = match.end()
                    node.text = text[cursor:]
                    if node.text:
                        node.set(XML_SPACE, "preserve")
                    else:
                        run.getparent().remove(run)
                payload = etree.tostring(root, encoding="UTF-8", xml_declaration=True, standalone=True)
            modified.writestr(entry, payload)
    if placed != replacements.keys():
        raise ValueError("部分 EndNote 引文未进入 Word，检查引用是否放在可编辑的正文、图注或表格中。")


def read_citations(word_path: Path, rewritten_path: Path, library_xml: Path):
    """解析已保存的 EndNote Word 字段, 将可读引文交给现有 Markdown 回转主流程.

    返回 `(pandoc_path, replacements, layout_marker)`，分别是 Pandoc 读取的 DOCX、占位符到 Markdown 引文的映射、以及保存 EN.Layout 的 HTML 注释. 常规引文还原为 `[@key]`, 附加选项或外库条目携带 Word 原字段.
    """
    records = None
    replacements = {}
    changed_parts = {}
    layout_marker = ""
    with ZipFile(word_path) as word:
        settings = _xml(word.read("word/settings.xml")) if "word/settings.xml" in word.namelist() else None
        layout = None
        variables = settings.find(W + "docVars") if settings is not None else None
        if variables is not None:
            layout = next((item.get(W + "val") for item in variables if item.get(W + "name") == "EN.Layout"), None)
            if layout:
                layout_marker = "<!-- endnote-layout " + _pack(layout) + " -->"
        for name in word.namelist():
            if not STORIES.fullmatch(name):
                continue
            payload = word.read(name)
            if b"EN.CITE" not in payload and b"EN.REFLIST" not in payload and not layout_marker:
                continue
            root = _xml(payload)
            # Pandoc 默认采用最终稿文字, 因此被修订删除或移出的 Word 运行不参与字段匹配.
            runs = [run for run in root.iter(W + "r")
                    if not any(parent.tag in {W + "del", W + "moveFrom"} for parent in run.iterancestors())]
            stack = []
            fields = []
            for index, run in enumerate(runs):
                for child in run:
                    if child.tag == W + "fldChar":
                        kind = child.get(W + "fldCharType")
                        if kind == "begin":
                            field_data = child.findtext(W + "fldData")
                            stack.append({"start": index, "instructions": [], "data": field_data})
                        elif kind == "end" and stack:
                            frame = stack.pop()
                            instruction = "".join(frame["instructions"]).strip()
                            command = instruction.split(maxsplit=2)
                            if command[:2] == ["ADDIN", "EN.CITE.DATA"] and stack and not stack[-1]["data"]:
                                stack[-1]["data"] = frame["data"]
                            if command[:2] in (["ADDIN", "EN.CITE"], ["ADDIN", "EN.REFLIST"]):
                                fields.append((frame["start"], index, command[1], command[2:] or [], frame["data"]))
                    elif child.tag == W + "instrText" and stack:
                        stack[-1]["instructions"].append(child.text or "")
            if any("EN.CITE" in "".join(frame["instructions"]) or "EN.REFLIST" in "".join(frame["instructions"]) for frame in stack):
                raise ValueError(f"{name} 中的 EndNote 字段没有结束标记。")
            if layout_marker:
                layout_xml = _xml(layout.encode("utf-8"))
                left = _text(layout_xml, "LeftDelim") or "{"
                right = _text(layout_xml, "RightDelim") or "}"
                if any(re.search(re.escape(left) + r"[^\r\n]*?#\d+(?:\b|@)[^\r\n]*?" + re.escape(right),
                                 "".join(node.text or "" for node in paragraph.iter(W + "t")))
                       for paragraph in root.iter(W + "p")):
                    raise ValueError("Word 中仍有 EndNote 临时引文。请在 Word 中更新引用和文献表并保存后再回转。")
            if not fields:
                continue
            seen_end = -1
            for start, end, command, inline, data in sorted(fields):
                if start <= seen_end:
                    raise ValueError(f"{name} 有相互重叠的 EndNote 字段。")
                seen_end = end
                span = runs[start:end + 1]
                paragraphs = {next(run.iterancestors(W + "p")) for run in span}
                if command == "EN.CITE":
                    if len(paragraphs) != 1:
                        raise ValueError(f"{name} 有跨段落的 EndNote 正文引文。")
                    if inline:
                        cite_xml = _xml(inline[0].encode("utf-8"))
                    elif data:
                        cite_xml = _xml(base64.b64decode(data).rstrip(b"\0"))
                    else:
                        raise ValueError(f"{name} 的 EndNote 字段缺少 Traveling Library 引文数据。")
                    if records is None:
                        records = _records(library_xml) if library_xml.is_file() else {}
                    keys = []
                    keep_field = False
                    for cite in cite_xml.findall("Cite"):
                        record = cite.find("record")
                        if record is None:
                            raise ValueError(f"{name} 的 EndNote 引文缺少原始文献记录。")
                        label = _text(record, "label")
                        number = _text(cite, "RecNum") or _text(record, "rec-number")
                        foreign_key = record.find("foreign-keys/key[@app='EN']")
                        database = foreign_key.get("db-id", "") if foreign_key is not None else ""
                        if KEY.fullmatch(label):
                            keys.append(label)
                        elif database.isalnum() and number.isdecimal():
                            keys.append(f"endnote-{database}-{number}")
                        else:
                            raise ValueError(f"{name} 的 EndNote 引文缺少 Label 和可用的库记录号。")
                        saved_record = records.get(label)
                        saved_key = saved_record.find("foreign-keys/key[@app='EN']") if saved_record is not None else None
                        has_options = any(child.tag not in {"Author", "Year", "RecNum", "IDText", "DisplayText", "record"} for child in cite)
                        keep_field |= (has_options or saved_key is None or saved_key.get("db-id") != database
                                       or _text(saved_record, "rec-number") != number)
                    if not keys:
                        raise ValueError(f"{name} 的 EndNote 字段没有可回转的引文。")
                    markdown = "[@" + "; @".join(keys) + "]"
                    if keep_field:
                        raw_runs = [etree.tostring(run, encoding="unicode", with_tail=False) for run in span]
                        stored = _pack({"keys": keys, "runs": raw_runs})
                        markdown = f'[{markdown}]{{{FIELD_ATTRIBUTE}="{stored}"}}'
                    token = f"MDCWYWCITATION{len(replacements) + 1:06d}END"
                    replacements[token] = markdown
                    replacement = etree.Element(W + "r")
                    etree.SubElement(replacement, W + "t").text = token
                    span[0].addprevious(replacement)
                for run in span:
                    run.getparent().remove(run)
                if command == "EN.REFLIST":
                    for paragraph in paragraphs:
                        if not any(node.tag in {W + "r", W + "drawing", W + "sectPr"} for node in paragraph.iterdescendants()):
                            parent = paragraph.getparent()
                            if parent.tag != W + "tc" or len(parent.findall(W + "p")) > 1:
                                parent.remove(paragraph)
            changed_parts[name] = etree.tostring(root, encoding="UTF-8", xml_declaration=True, standalone=True)
        if not changed_parts:
            return word_path, replacements, ""
        with ZipFile(rewritten_path, "w", ZIP_DEFLATED) as modified:
            for entry in word.infolist():
                modified.writestr(entry, changed_parts[entry.filename] if entry.filename in changed_parts else word.read(entry))
    return rewritten_path, replacements, layout_marker
