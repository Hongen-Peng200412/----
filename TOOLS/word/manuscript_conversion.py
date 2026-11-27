"""在 Markdown、论文 Word 版式和表格文件之间保留可编辑结构."""

from __future__ import annotations

import base64
import copy
import errno
import html
from io import BytesIO
import importlib.util
import json
import os
import re
import shutil
import subprocess
import sys
import tempfile
import time
import zlib
from pathlib import Path
from zipfile import ZIP_DEFLATED, ZipFile

ROOT = Path(__file__).resolve().parents[2]
sys.path.insert(0, str(ROOT))
from TOOLS.runtime.paths import configure_runtime
configure_runtime(ROOT)
from TOOLS.ppt.ppt_figures import export_ppt_figures, picture_markup, read_ppt_figures
from TOOLS.word.endnote_citations import prepare_citations, read_citations, write_citations


DEPENDENCIES = ROOT / "TOOLS/runtime/.manuscript_deps"
TEMP_ROOT = ROOT / "temp"
CSL = Path(__file__).with_name("nature_article.csl")
ENDNOTE_XML = ROOT / "references.endnote" / "records.xml"
OPERATION_REFERENCE = Path(r"D:\OneDrive\Operation.docx")
CITATION_STYLE_PREFIX = "MDCITE_"
FIGURE_REFERENCE_STYLE_PREFIX = "MDFIGREF_"
BIBLIOGRAPHY_STYLE = "MDConverterBibliography"
FRONT_MATTER_STYLES = ("Manuscript Title", "Manuscript Authors", "Manuscript Affiliation", "Manuscript Correspondence")
PANDOC_INPUT = "markdown+pipe_tables+raw_html+tex_math_dollars+citations"
PANDOC_OUTPUT = "markdown+pipe_tables+raw_html-simple_tables-grid_tables-multiline_tables"
XLSX_DIRECTIVE = re.compile(r"<!--\s*xlsx-table\s+(\{.*?\})\s*-->", re.I | re.S)
HTML_TABLE = re.compile(r"<table\b[^>]*>.*?</table\s*>", re.I | re.S)
HTML_TABLE_NOTE = re.compile(r'<p\b[^>]*\bclass=["\']table-note["\'][^>]*>.*?</p\s*>', re.I | re.S)
TABLE_NOTE_STYLE = "MDTableNote"
BOOKTABS_DESCRIPTION_PREFIX = "MDBOOKTABS_"
MARKED_IMAGE = re.compile(r"(!\[[^\]]*\]\()&&\"([^\"]+)\"(\))")
STANDALONE_IMAGE = re.compile(r"(?m)^\s*&&\"([^\"]+)\"\s*$")
PPT_FIGURE = re.compile(r'(?m)^[ \t]*\{\{pptfig:"([^"\r\n]+)"\|([^|}\r\n]+)(?:\|width=([0-9]+(?:\.[0-9]+)?)in)?\}\}[ \t]*$')
PPT_TITLE_PREFIX = "MDPPTFIG_"
PPT_EDITED_TITLE_PREFIX = "MDPPTEDIT_"
PPT_EDITED_COMMENT = re.compile(r"<!--\s*pptfig-edited\s+(\{.*\})\s*-->", re.S)
PPT_EDITED_SOURCE = re.compile(r"<!--\s*pptfig-edited\s+(\{.*?\})\s*-->", re.S)
FIGURE_REFERENCE = re.compile(r"\{\{(?:([^|{}\r\n]+)\|)?figref:([^\s|{}]+)(?:\|([a-z](?:[,–-][a-z])*))?\}\}")
MANUAL_FIGURE_NUMBER = re.compile(r"^(?:图\s*\d+|Fig(?:ure)?\.?\s*\d+)\s*[｜|:：]\s*", re.I)


def ensure_dependencies() -> str:
    """准备转换所需依赖,并返回内置 Pandoc 可执行文件路径."""
    pandoc = DEPENDENCIES / "pypandoc" / "files" / "pandoc.exe"
    required = ("docx", "openpyxl", "lxml", "pptx", "PIL")
    if pandoc.is_file() and all(importlib.util.find_spec(name) for name in required):
        return str(pandoc)
    if DEPENDENCIES.is_dir() and str(DEPENDENCIES) not in sys.path:
        sys.path.append(str(DEPENDENCIES))
    if pandoc.is_file() and all(importlib.util.find_spec(name) for name in required):
        return str(pandoc)
    if not pandoc.is_file() or any(importlib.util.find_spec(name) is None for name in required):
        print("首次运行：正在安装转换依赖到TOOLS/runtime/.manuscript_deps 目录……")
        command = [
            sys.executable, "-m", "pip", "install", "--disable-pip-version-check",
            "--target", str(DEPENDENCIES), "pypandoc_binary==1.17",
            "python-docx==1.2.0", "openpyxl==3.1.5", "lxml==6.1.3",
            "python-pptx==1.0.2", "Pillow==11.3.0",
        ]
        subprocess.run(command, check=True)
        if str(DEPENDENCIES) not in sys.path:
            sys.path.append(str(DEPENDENCIES))
        if pandoc.is_file():
            return str(pandoc)
    raise RuntimeError("无法找到 Pandoc。")


def run_pandoc(pandoc: str, source: str, source_format: str,
               target_format: str, extra: list[str] | None = None,
               output: Path | None = None) -> str:
    """用 UTF-8 文本经 Pandoc 转换;输出 DOCX 时写入指定文件."""
    command = [pandoc, "--from", source_format, "--to", target_format]
    command.extend(extra or [])
    if output is not None:
        command.extend(["--output", str(output)])
    result = subprocess.run(
        command, input=source.encode("utf-8"),
        stdout=subprocess.PIPE, stderr=subprocess.PIPE, check=False,
    )
    stderr = result.stderr.decode("utf-8", errors="replace")
    if result.returncode:
        raise RuntimeError(f"Pandoc 转换失败：\n{stderr.strip()}")
    if "Could not convert TeX math" in stderr:
        raise ValueError(f"有公式无法转换为可编辑的 Word 公式：\n{stderr.strip()}")
    if stderr.strip():
        print(stderr.strip(), file=sys.stderr)
    return result.stdout.decode("utf-8")


def _as_json(pandoc: str, source: str, source_format: str,
             extra: list[str] | None = None) -> dict:
    return json.loads(run_pandoc(pandoc, source, source_format, "json", extra))


def _resolve_source(raw: str, base: Path) -> Path:
    candidate = Path(raw.replace("\\", "/"))
    if not candidate.is_absolute():
        candidate = base / candidate
    candidate = candidate.resolve()
    if not candidate.is_file():
        raise FileNotFoundError(f"资源文件不存在：{candidate}")
    return candidate


def _flat_opc_to_docx(source: Path, target: Path) -> None:
    """将 Word 导出的 Flat OPC 副本还原成 Pandoc 可读取的 DOCX."""
    from lxml import etree

    package_ns = "http://schemas.microsoft.com/office/2006/xmlPackage"
    types_ns = "http://schemas.openxmlformats.org/package/2006/content-types"
    package = etree.parse(str(source)).getroot()
    types = etree.Element(f"{{{types_ns}}}Types", nsmap={None: types_ns})
    with ZipFile(target, "w", compression=ZIP_DEFLATED) as archive:
        for part in package:
            name = part.get(f"{{{package_ns}}}name")
            content_type = part.get(f"{{{package_ns}}}contentType")
            if not name or not name.startswith("/") or not content_type or len(part) != 1:
                raise ValueError(f"Word 版式副本包含无效的包部件：{name!r}")
            payload = part[0]
            if payload.tag == f"{{{package_ns}}}xmlData" and len(payload) == 1:
                data = etree.tostring(payload[0], encoding="UTF-8", xml_declaration=True)
            elif payload.tag == f"{{{package_ns}}}binaryData":
                data = base64.b64decode("".join(payload.itertext()))
            else:
                raise ValueError(f"Word 版式副本包含无法识别的包部件：{name}")
            archive.writestr(name.lstrip("/"), data)
            etree.SubElement(types, f"{{{types_ns}}}Override",
                             PartName=name, ContentType=content_type)
        archive.writestr("[Content_Types].xml",
                         etree.tostring(types, encoding="UTF-8", xml_declaration=True))


def _snapshot_operation_reference(reference: Path, directory: Path) -> Path:
    """复制版式文件;若被 Word 独占打开,则读取当前打开文档的副本."""
    snapshot = directory / "operation_reference.docx"
    try:
        shutil.copyfile(reference, snapshot)
        return snapshot
    except PermissionError as error:
        flat_opc = directory / "operation_reference.xml"
        helper = ROOT / "TOOLS/word" / "snapshot_open_word.ps1"
        result = subprocess.run(
            ["powershell.exe", "-NoProfile", "-ExecutionPolicy", "Bypass",
             "-File", str(helper), "-ReferencePath", str(reference),
             "-OutputPath", str(flat_opc)],
            stdout=subprocess.PIPE, stderr=subprocess.PIPE, check=False,
        )
        if result.returncode:
            details = result.stderr.decode("utf-8", errors="replace").strip()
            raise PermissionError(
                f"无法读取正在使用的 Word 版式文件：{reference}。"
                "请在 Word 中关闭它，或用 --reference 指定可读取的副本。"
                + (f"\n{details}" if details else "")
            ) from error
        _flat_opc_to_docx(flat_opc, snapshot)
        print(f"提示：{reference} 正在 Word 中打开，已使用当前打开文档的版式副本。",
              file=sys.stderr)
        return snapshot


def _xlsx_to_html(spec: dict, base: Path) -> str:
    """把一个 XLSX 工作表区域转换成保留合并关系的 HTML 表格."""
    from openpyxl import load_workbook
    from openpyxl.utils.cell import range_boundaries

    path = _resolve_source(spec["path"], base)
    workbook = load_workbook(path, data_only=False, read_only=False)
    values = load_workbook(path, data_only=True, read_only=False)
    try:
        sheet_name = spec.get("sheet") or workbook.sheetnames[0]
        sheet = workbook[sheet_name]
        value_sheet = values[sheet_name]
        region = spec.get("range") or sheet.calculate_dimension()
        min_col, min_row, max_col, max_row = range_boundaries(region)
        merges = {}
        covered = set()
        for merged in sheet.merged_cells.ranges:
            intersects = not (
                merged.max_col < min_col or merged.min_col > max_col
                or merged.max_row < min_row or merged.min_row > max_row
            )
            if not intersects:
                continue
            inside = (min_col <= merged.min_col <= merged.max_col <= max_col
                      and min_row <= merged.min_row <= merged.max_row <= max_row)
            if not inside:
                raise ValueError(f"XLSX 区域 {region} 截断了合并单元格 {merged}")
            merges[(merged.min_row, merged.min_col)] = (
                merged.max_row - merged.min_row + 1,
                merged.max_col - merged.min_col + 1,
            )
            for row in range(merged.min_row, merged.max_row + 1):
                for col in range(merged.min_col, merged.max_col + 1):
                    if (row, col) != (merged.min_row, merged.min_col):
                        covered.add((row, col))
        parts = ["<table>"]
        if spec.get("caption"):
            parts.append(f"<caption>{html.escape(str(spec['caption']))}</caption>")
        for row in range(min_row, max_row + 1):
            parts.append("<tr>")
            for col in range(min_col, max_col + 1):
                if (row, col) in covered:
                    continue
                tag = "th" if row == min_row and spec.get("header", True) else "td"
                rowspan, colspan = merges.get((row, col), (1, 1))
                attrs = (f' rowspan="{rowspan}"' if rowspan > 1 else "")
                attrs += f' colspan="{colspan}"' if colspan > 1 else ""
                visible = value_sheet.cell(row, col).value
                value = visible if visible is not None else sheet.cell(row, col).value
                content = "" if value is None else html.escape(str(value))
                parts.append(f"<{tag}{attrs}>{content}</{tag}>")
            parts.append("</tr>")
        parts.append("</table>")
        return "".join(parts)
    finally:
        workbook.close()
        values.close()


def _prepare_markdown(source: str, base: Path) -> tuple[str, dict[str, str]]:
    tables = {}

    def replace_table(match: re.Match, markup: str) -> str:
        token = f"MDCONVERTTABLE{len(tables) + 1:06d}"
        tables[token] = markup
        return f"\n\n{token}\n\n"

    def xlsx_match(match: re.Match) -> str:
        try:
            spec = json.loads(match.group(1))
        except json.JSONDecodeError as exc:
            raise ValueError(f"XLSX 表格指令不是有效 JSON：{match.group(0)}") from exc
        return replace_table(match, _xlsx_to_html(spec, base))

    source = XLSX_DIRECTIVE.sub(xlsx_match, source)
    source = HTML_TABLE.sub(lambda match: replace_table(match, match.group(0)), source)
    source = HTML_TABLE_NOTE.sub(lambda match: replace_table(match, match.group(0)), source)

    def image_match(match: re.Match) -> str:
        path = _resolve_source(match.group(2), base).as_posix()
        return match.group(1) + f"<{path}>" + match.group(3)

    source = MARKED_IMAGE.sub(image_match, source)
    source = STANDALONE_IMAGE.sub(
        lambda match: f'![](<{_resolve_source(match.group(1), base).as_posix()}>)',
        source,
    )
    source = re.sub(
        r"(?<![\\$])\$(?!\$)([^$\n]*?)(?<![\\$])\$(?!\$)",
        lambda match: "$" + match.group(1).strip() + "$",
        source,
    )
    def align_multiline_math(match: re.Match) -> str:
        original_expression = match.group(1).strip()
        expression = original_expression
        if r"\begin{" in expression:
            return match.group(0)
        if len(expression) > 180 and r"\qquad" in expression:
            expression = expression.replace(r"\qquad", r"\\", 1)
        lines = []
        depth = 0
        segment_start = 0
        index = 0
        while index < len(expression):
            if expression[index] == "{":
                depth += 1
            elif expression[index] == "}":
                depth -= 1
            elif depth == 0 and expression.startswith(r"\\", index):
                lines.append(expression[segment_start:index].strip())
                index += 2
                segment_start = index
                continue
            index += 1
        if lines:
            lines.append(expression[segment_start:].strip())
            lines = ["& " + line for line in lines]
            return "$$\n\\begin{aligned}\n" + (r" \\" + "\n").join(lines) + "\n\\end{aligned}\n$$"
        return match.group(0)

    source = re.sub(r"\$\$([\s\S]*?)\$\$", align_multiline_math, source)
    return source, tables


def _split_softbreak_paragraphs(document: dict) -> None:
    """把源稿相邻正文行视为独立段落,保留列表与表格结构."""
    def split_blocks(blocks: list[dict]) -> list[dict]:
        result = []
        for block in blocks:
            kind = block["t"]
            if kind in ("Para", "Plain"):
                pieces = [[]]
                for inline in block["c"]:
                    if inline.get("t") == "SoftBreak":
                        if pieces[-1]:
                            pieces.append([])
                    else:
                        pieces[-1].append(inline)
                result.extend({"t": kind, "c": part} for part in pieces if part)
                continue
            if kind == "Div":
                block["c"][1] = split_blocks(block["c"][1])
            elif kind == "BlockQuote":
                block["c"] = split_blocks(block["c"])
            elif kind == "BulletList":
                block["c"] = [split_blocks(item) for item in block["c"]]
            elif kind == "OrderedList":
                block["c"][1] = [split_blocks(item) for item in block["c"][1]]
            result.append(block)
        return result

    document["blocks"] = split_blocks(document["blocks"])


def _remove_duplicate_captions(document: dict) -> None:
    """消除 Word 回转时紧邻图表重复出现的同名图题或表题."""
    def inline_text(inlines: list[dict]) -> str:
        pieces = []
        for inline in inlines:
            if not isinstance(inline, dict):
                continue
            kind = inline.get("t")
            if kind == "Str":
                pieces.append(inline["c"])
            elif kind in ("Space", "SoftBreak"):
                pieces.append(" ")
            elif isinstance(inline.get("c"), list):
                pieces.append(inline_text(inline["c"]))
        return "".join(pieces).strip()

    def block_text(block: dict) -> str:
        return inline_text(block["c"]) if block["t"] in ("Para", "Plain") else ""

    blocks = document["blocks"]
    remove = set()
    for index, block in enumerate(blocks):
        if block["t"] not in ("Table", "Figure"):
            continue
        caption_blocks = block["c"][1][1]
        caption = " ".join(block_text(item) for item in caption_blocks).strip()
        if not caption:
            continue
        for neighbor in (index - 1, index + 1):
            if 0 <= neighbor < len(blocks) and block_text(blocks[neighbor]) == caption:
                remove.add(neighbor)
    document["blocks"] = [block for index, block in enumerate(blocks) if index not in remove]


def _insert_tables(document: dict, tables: dict[str, str], pandoc: str) -> None:
    """把 HTML 表格换成原生表格节点, 按 Markdown 语法读取回转稿中的文献引用."""
    parsed = {}

    def restore_citation(node):
        if node.get("t") != "Span":
            return node
        literal = dict(node["c"][0][2]).get("endnote-markdown")
        if literal is None:
            return node
        blocks = _as_json(pandoc, literal, PANDOC_INPUT)["blocks"]
        if len(blocks) == 1 and blocks[0]["t"] == "Para" and len(blocks[0]["c"]) == 1:
            return blocks[0]["c"][0]
        raise ValueError("HTML 表格的 endnote-markdown 属性需要包含一组完整引文。")

    for token, markup in tables.items():
        # HTML 表体与表注中的美元公式也按原生数学解析, 如 $\\mathrm{PRAUC}_{0.3}$.
        is_note = HTML_TABLE_NOTE.fullmatch(markup)
        is_booktabs = re.search(r'\bdata-layout=["\']booktabs["\']', markup, re.I)
        table_doc = _as_json(pandoc, markup, "html+tex_math_dollars" if is_note or is_booktabs else "html")
        if "data-endnote-markdown" in markup:
            table_doc["blocks"] = _walk_nodes(table_doc["blocks"], restore_citation)
        if is_note:
            parsed[token] = {"t": "Div", "c": [["", ["table-note"], []], table_doc["blocks"]]}
            continue
        candidates = [block for block in table_doc["blocks"] if block["t"] == "Table"]
        if len(candidates) != 1:
            raise ValueError(f"无法把表格转换为 Word 原生表格：{token}")
        parsed[token] = candidates[0]

    def walk_blocks(blocks: list[dict]) -> list[dict]:
        output = []
        for block in blocks:
            if block["t"] in ("Para", "Plain"):
                inlines = block["c"]
                if len(inlines) == 1 and inlines[0].get("t") == "Str":
                    token = inlines[0]["c"]
                    if token in parsed:
                        output.append(copy.deepcopy(parsed[token]))
                        continue
            if block["t"] in ("Div", "BlockQuote"):
                index = 1 if block["t"] == "Div" else None
                if index is None:
                    block["c"] = walk_blocks(block["c"])
                else:
                    block["c"][index] = walk_blocks(block["c"][index])
            output.append(block)
        return output

    document["blocks"] = walk_blocks(document["blocks"])
    if any(token in json.dumps(document, ensure_ascii=False) for token in parsed):
        raise ValueError("有表格占位符没有被识别，请检查其前后是否单独成段。")


def _walk_nodes(value, transform):
    if isinstance(value, list):
        return [_walk_nodes(item, transform) for item in value]
    if isinstance(value, dict):
        replacement = transform(value)
        if replacement is not value:
            return replacement
        if "c" in value:
            value["c"] = _walk_nodes(value["c"], transform)
    return value


def _citation_keys(document: dict) -> list[str]:
    keys = []

    def collect(node: dict):
        if node.get("t") == "Cite":
            for citation in node["c"][0]:
                key = citation["citationId"]
                if key not in keys:
                    keys.append(key)
        return node

    _walk_nodes(document["blocks"], collect)
    return keys


def _encode_references(document: dict, keys: list[str], figure_numbers: dict[str, int], source_directory: Path,
                       reference_numbers: dict[Path, dict[str, int]]) -> None:
    """将文献与图引用写入 Word 字符样式, 本稿及外稿都沿各自插图顺序编号.

    source_directory 是当前 Markdown 所在目录, 用于解析外稿相对路径, 与 Word 输出目录无关.
    reference_numbers 缓存本次编译已读取的 Markdown 绝对路径 -> 图名/整数编号, 供预检及正式生成共用.
    本稿样式保留原引用字面量; 外稿样式保存 literal 和 source 绝对路径, 供回转到其他目录时重算路径.
    外稿只读取 pptfig/pptfig-edited 定义, 不递归编译正文或导出其图片.
    """
    order = {key: index + 1 for index, key in enumerate(keys)}

    # Pandoc 会把带空格的路径拆成 Str/Space; 只拼回完整跨文件引用, 不改代码块或普通文字的格式节点.
    pending = [document['blocks']]
    while pending:
        value = pending.pop()
        if isinstance(value, dict):
            if 'c' in value:
                pending.append(value['c'])
        elif isinstance(value, list):
            index = 0
            while index < len(value):
                node = value[index]
                if isinstance(node, dict) and node.get('t') == 'Str' and '{{' in node['c']:
                    end = index + 1
                    text = node['c']
                    while text.rfind('{{') > text.rfind('}}') and end < len(value) and isinstance(value[end], dict) and value[end].get('t') in ('Str', 'Space'):
                        text += value[end]['c'] if value[end]['t'] == 'Str' else ' '
                        end += 1
                    if end > index + 1 and any(match.group(1) is not None for match in FIGURE_REFERENCE.finditer(text)):
                        value[index:end] = [{'t': 'Str', 'c': text}]
                pending.append(value[index])
                index += 1

    def convert(node: dict):
        if node.get("t") == "Str" and ("{{figref:" in node["c"] or "|figref:" in node["c"]):
            text = node["c"]
            inlines = []
            cursor = 0
            for match in FIGURE_REFERENCE.finditer(text):
                reference_path, name, panels = match.groups()
                numbers = figure_numbers
                reference_source = None
                if reference_path is not None:
                    reference_source = (source_directory / reference_path).resolve()
                    if reference_source not in reference_numbers:
                        referenced_text = reference_source.read_text(encoding='utf-8')
                        definitions = [(item.start(), item.group(2).strip()) for item in PPT_FIGURE.finditer(referenced_text)]
                        definitions.extend((item.start(), json.loads(item.group(1))['name']) for item in PPT_EDITED_SOURCE.finditer(referenced_text))
                        numbers = {}
                        for _, figure_name in sorted(definitions):
                            if figure_name in numbers:
                                raise ValueError(f'目标稿件重复插图: {reference_source}: {figure_name}')
                            numbers[figure_name] = len(numbers) + 1
                        reference_numbers[reference_source] = numbers
                    numbers = reference_numbers[reference_source]
                names = name.split(",")
                for figure_name in names:
                    if figure_name not in numbers:
                        location = f' ({reference_source})' if reference_source is not None else ''
                        raise ValueError(f"正文引用的图名没有插图定义：{figure_name}{location}")
                if len(names) > 1 and panels:
                    raise ValueError("多个图片的组合引用不能附加面板；请分别引用各图的面板")
                if match.start() > cursor:
                    inlines.append({"t": "Str", "c": text[cursor:match.start()]})
                literal = match.group(0)
                stored = json.dumps({'literal': literal, 'source': reference_source.as_posix()}, ensure_ascii=False) if reference_source is not None else literal
                marker = base64.urlsafe_b64encode(zlib.compress(stored.encode("utf-8"))).decode("ascii").rstrip("=")
                if len(names) == 1:
                    visible = f"Fig. {numbers[name]}"
                else:
                    ranges = []
                    start = end = numbers[names[0]]
                    for figure_name in names[1:]:
                        number = numbers[figure_name]
                        if number == end + 1:
                            end = number
                        else:
                            ranges.append(str(start) if start == end else f"{start}–{end}")
                            start = end = number
                    ranges.append(str(start) if start == end else f"{start}–{end}")
                    visible = "Figs. " + ", ".join(ranges)
                if panels:
                    visible += panels.replace("-", "–").replace(",", ", ")
                inlines.append({"t": "Span", "c": [
                    ["", [], [["custom-style", FIGURE_REFERENCE_STYLE_PREFIX + marker]]],
                    [{"t": "Str", "c": visible}],
                ]})
                cursor = match.end()
            inlines.append({"t": "Str", "c": text[cursor:]})
            if any("{{figref:" in item.get("c", "") or "|figref:" in item.get("c", "") for item in inlines if item["t"] == "Str"):
                raise ValueError("图片正文引用格式无效；使用 {{figref:图名|a,b}} 或 {{相对路径|figref:图名|a,b}}")
            return {"t": "Span", "c": [["", [], []], inlines]}
        if node.get("t") != "Cite":
            return node
        cited = [entry["citationId"] for entry in node["c"][0]]
        literal = "[@" + "; @".join(cited) + "]"
        marker = base64.urlsafe_b64encode(zlib.compress(literal.encode("utf-8"))).decode("ascii").rstrip("=")
        style = CITATION_STYLE_PREFIX + marker
        visible = ",".join(str(order[key]) for key in cited)
        return {
            "t": "Span", "c": [
                ["", [], [["custom-style", style]]],
                [{"t": "Superscript", "c": [{"t": "Str", "c": visible}]}],
            ],
        }

    document["blocks"] = _walk_nodes(document["blocks"], convert)


def _append_bibliography(document: dict, original: dict, pandoc: str,
                         bibliography: Path, keys: list[str]) -> None:
    if not keys:
        return
    if not bibliography.is_file():
        raise FileNotFoundError(f"引用了 .bib 键，但找不到文献库：{bibliography}")
    processed = _as_json(
        pandoc, json.dumps(original, ensure_ascii=False), "json",
        ["--citeproc", f"--bibliography={bibliography}", f"--csl={CSL}"],
    )
    reference_divs = [
        block for block in processed["blocks"]
        if block.get("t") == "Div" and block["c"][0][0] == "refs"
    ]
    if len(reference_divs) != 1:
        raise RuntimeError("无法生成参考文献列表，请检查 .bib 中的引用键。")
    reference_entries = reference_divs[0]["c"][1]
    if len(reference_entries) != len(keys):
        raise ValueError("部分引用键没有在 .bib 中找到，参考文献数量与引用键不一致。")
    heading = {"t": "Para", "c": [{"t": "Strong", "c": [{"t": "Str", "c": "References"}]}]}
    paragraphs = [heading]
    for entry in reference_entries:
        paragraphs.extend(entry["c"][1])
    for paragraph in paragraphs:
        if paragraph["t"] not in ("Para", "Plain"):
            continue
        document["blocks"].append({
            "t": "Div", "c": [
                ["", [], [["custom-style", BIBLIOGRAPHY_STYLE]]],
                [paragraph],
            ],
        })


def _format_content_paragraphs(document, body_spacing: float, body_indent: float, *, center_authors: bool) -> None:
    """设置论文开头和正文段落节奏, 并使块级公式保持独立、居中."""
    from docx.enum.text import WD_ALIGN_PARAGRAPH
    from docx.oxml.ns import qn
    from docx.shared import Pt

    for paragraph in document.paragraphs:
        paragraph_format = paragraph.paragraph_format
        if paragraph.style.name in FRONT_MATTER_STYLES:
            # 署名对齐取决于版式, 四种开头段落均独立于章节大纲和正文缩进.
            is_title = paragraph.style.name == "Manuscript Title"
            paragraph.alignment = (WD_ALIGN_PARAGRAPH.CENTER if center_authors and paragraph.style.name == "Manuscript Authors"
                                   else WD_ALIGN_PARAGRAPH.JUSTIFY)
            paragraph_format.first_line_indent = Pt(0)
            paragraph_format.left_indent = Pt(0)
            paragraph_format.right_indent = Pt(0)
            paragraph_format.line_spacing = 2.0 if is_title else 1.5
            paragraph_format.space_before = Pt(0)
            paragraph_format.space_after = Pt(6)
            paragraph_format.keep_together = True
            paragraph_format.keep_with_next = paragraph.style.name != "Manuscript Correspondence"
            for run in paragraph.runs:
                run.font.name = "Times New Roman"
                run.font.size = Pt(14 if is_title else 12)
                if is_title:
                    run.font.bold = True
        elif paragraph._p.find(qn("m:oMathPara")) is not None:
            paragraph.alignment = WD_ALIGN_PARAGRAPH.CENTER
            paragraph_format.first_line_indent = Pt(0)
            paragraph_format.line_spacing = 1.0
            paragraph_format.space_before = Pt(9)
            paragraph_format.space_after = Pt(11)
            paragraph_format.keep_together = True
        elif paragraph.style.name.startswith("Heading"):
            paragraph_format.first_line_indent = Pt(0)
            paragraph_format.keep_with_next = True
        elif paragraph.style.name == BIBLIOGRAPHY_STYLE and paragraph.text == "References":
            paragraph.alignment = WD_ALIGN_PARAGRAPH.LEFT
            paragraph_format.first_line_indent = Pt(0)
            paragraph_format.keep_with_next = True
        elif paragraph.style.name in ("Body Text", "First Paragraph", "Normal"):
            if paragraph.text.strip():
                paragraph_format.first_line_indent = Pt(body_indent)
                paragraph_format.line_spacing = body_spacing
                paragraph_format.space_after = Pt(6)
        elif paragraph.style.name in ("Figure Caption", "Image Caption"):
            paragraph_format.first_line_indent = Pt(0)
            paragraph_format.keep_together = True
        elif paragraph.style.name == "Table Caption":
            paragraph_format.first_line_indent = Pt(0)
            paragraph_format.keep_with_next = True
        if paragraph._p.find(".//" + qn("w:drawing")) is not None:
            paragraph_format.first_line_indent = Pt(0)
            paragraph_format.keep_with_next = True


def _layout_images(document, alignment: str, sizing: str) -> None:
    """按版心及紧邻图注的高度等比放置独立图片, 保留行内图片的原有排版."""
    from docx.enum.text import WD_ALIGN_PARAGRAPH
    from docx.oxml.ns import qn
    from docx.shared import Pt

    alignments = {
        "left": WD_ALIGN_PARAGRAPH.LEFT,
        "center": WD_ALIGN_PARAGRAPH.CENTER,
        "right": WD_ALIGN_PARAGRAPH.RIGHT,
    }
    section = document.sections[0]
    max_width = section.page_width - section.left_margin - section.right_margin
    page_height = section.page_height - section.top_margin - section.bottom_margin
    max_height = int(page_height * 0.85)
    paragraphs = {id(item._p): item for item in document.paragraphs}
    for shape in document.inline_shapes:
        paragraph_element = shape._inline.getparent()
        while paragraph_element is not None and paragraph_element.tag != qn("w:p"):
            paragraph_element = paragraph_element.getparent()
        if paragraph_element is None:
            continue
        paragraph = paragraphs.get(id(paragraph_element))
        if (paragraph is None or paragraph.text.strip()
                or len(paragraph._p.findall(".//" + qn("wp:inline"))) != 1):
            continue
        paragraph.alignment = alignments[alignment]
        paragraph.paragraph_format.line_spacing = 1.0
        paragraph.paragraph_format.space_before = Pt(0)
        paragraph.paragraph_format.space_after = Pt(0)
        if (sizing == "fit" and shape.width and shape.height
                and not shape._inline.docPr.get("title", "").startswith(PPT_EDITED_TITLE_PREFIX)):
            image_max_height = max_height
            caption = paragraphs.get(id(paragraph_element.getnext()))
            if caption is not None and caption.style.name in ("Figure Caption", "Image Caption"):
                # 中文按全字宽、英文按平均字宽估计图注行数; 含中文或使用华文仿宋时预留较高行框, 英文 Times New Roman 单独估计.
                caption_size = max((run.font.size.pt for run in caption.runs if run.font.size), default=12)
                text_width = sum(1.0 if ord(char) >= 0x2E80 else 0.5 for char in caption.text) * caption_size
                caption_lines = int(text_width / (max_width / Pt(1))) + 1
                spacing = caption.paragraph_format.line_spacing or caption.style.paragraph_format.line_spacing or 1.0
                has_cjk = any(ord(char) >= 0x2E80 for char in caption.text)
                line_box_factor = 1.7 if has_cjk or any(run.font.name == "华文仿宋" for run in caption.runs) else 1.15
                line_height = spacing.pt if hasattr(spacing, "pt") else caption_size * spacing * line_box_factor
                caption_page_height = page_height
                grid = section._sectPr.find(qn("w:docGrid"))
                if has_cjk and grid is not None and grid.get(qn("w:type")) in ("lines", "linesAndChars"):
                    # 中文模板按文档网格排图注;字号估计不能小于实际网格行高.
                    grid_pitch = int(grid.get(qn("w:linePitch"), "0")) / 20
                    if grid_pitch > 0:
                        line_height = max(line_height, grid_pitch)
                        caption_page_height = int(page_height / Pt(grid_pitch)) * Pt(grid_pitch)
                caption_before = caption.paragraph_format.space_before or caption.style.paragraph_format.space_before or Pt(0)
                caption_after = caption.paragraph_format.space_after or caption.style.paragraph_format.space_after or Pt(6)
                caption_height = Pt(caption_lines * line_height) + caption_before + caption_after
                # 额外 12 pt 覆盖行内图片的基线留白; 图片与图注保持相邻, 不改变图片像素或宽高比.
                image_max_height = min(max_height, max(int(Pt(1)), caption_page_height - caption_height - Pt(12)))
                paragraph.paragraph_format.keep_with_next = True
            width, height = shape.width, shape.height
            if max_width * height <= image_max_height * width:
                shape.width = max_width
                shape.height = round(height * max_width / width)
            else:
                shape.width = round(width * image_max_height / height)
                shape.height = image_max_height


def _remove_heading_numbering(document) -> None:
    """清除参考模板附着在标题样式上的自动章节编号."""
    from docx.oxml.ns import qn

    heading_ids = set()
    for level in range(1, 7):
        name = f"Heading {level}"
        if name not in document.styles:
            continue
        style = document.styles[name]
        heading_ids.add(style.style_id)
        if style.element.pPr is not None and style.element.pPr.numPr is not None:
            style.element.pPr.remove(style.element.pPr.numPr)
    for paragraph in document.paragraphs:
        if paragraph.style.style_id not in heading_ids:
            continue
        if paragraph._p.pPr is not None and paragraph._p.pPr.numPr is not None:
            paragraph._p.pPr.remove(paragraph._p.pPr.numPr)
    numbering = document.part.numbering_part.element
    for level in numbering.iter(qn("w:lvl")):
        linked_style = level.find(qn("w:pStyle"))
        if linked_style is not None and linked_style.get(qn("w:val")) in heading_ids:
            level.remove(linked_style)


def _fit_long_equations(document, size_half_points: int) -> None:
    """仅缩小超长块级公式,避免公式内容伸入页边距."""
    from docx.oxml import OxmlElement
    from docx.oxml.ns import qn

    for equation in document.element.body.iter(qn("m:oMathPara")):
        text_length = sum(len(item.text or "") for item in equation.iter(qn("m:t")))
        if text_length < 120:
            continue
        for math_run in equation.iter(qn("m:r")):
            properties = math_run.find(qn("w:rPr"))
            if properties is None:
                properties = OxmlElement("w:rPr")
                math_run.insert(0, properties)
            size = properties.find(qn("w:sz"))
            if size is None:
                size = OxmlElement("w:sz")
                properties.append(size)
            size.set(qn("w:val"), str(size_half_points))


def _repair_underbraces(document) -> None:
    """把 Pandoc 写出的固定宽度 ⏟ 转成 Word 可伸展的下括号."""
    from docx.oxml import OxmlElement
    from docx.oxml.ns import qn

    for inner in list(document.element.body.iter(qn("m:limLow"))):
        base = inner.find(qn("m:e"))
        limit = inner.find(qn("m:lim"))
        if base is None or limit is None:
            continue
        marker = "".join(item.text or "" for item in limit.iter(qn("m:t")))
        if marker != "⏟":
            continue
        group = OxmlElement("m:groupChr")
        properties = OxmlElement("m:groupChrPr")
        character = OxmlElement("m:chr")
        character.set(qn("m:val"), "⏟")
        position = OxmlElement("m:pos")
        position.set(qn("m:val"), "bot")
        properties.extend((character, position))
        group.append(properties)
        inner.remove(base)
        group.append(base)
        inner.getparent().replace(inner, group)


def _apply_nature_layout(path: Path, image_align: str, image_size: str) -> None:
    """按作者确认的 Results 参考稿设置 Nature 版的页面、正文和章节样式."""
    from docx import Document
    from docx.enum.text import WD_ALIGN_PARAGRAPH
    from docx.oxml import OxmlElement
    from docx.oxml.ns import qn
    from docx.shared import Inches, Pt, RGBColor
    from docx.text.paragraph import Paragraph

    document = Document(path)
    for section in document.sections:
        section.page_width = Inches(8.27)
        section.page_height = Inches(11.69)
        section.top_margin = Inches(1)
        section.bottom_margin = Inches(1)
        section.left_margin = Inches(1)
        section.right_margin = Inches(1)
        sect_pr = section._sectPr
        for old in sect_pr.findall(qn("w:lnNumType")):
            sect_pr.remove(old)
    document.styles["Normal"].paragraph_format.alignment = WD_ALIGN_PARAGRAPH.JUSTIFY
    for style in document.styles:
        if style.type != 1:
            continue
        style.font.name = "Times New Roman"
        style.font.size = Pt(12)
        style.font.color.rgb = RGBColor(0, 0, 0)
        style.paragraph_format.line_spacing = 2
        style.paragraph_format.space_before = Pt(0)
        style.paragraph_format.space_after = Pt(6)
    if "Image Caption" in document.styles:
        document.styles["Image Caption"].font.italic = False
    for level in range(1, 7):
        name = f"Heading {level}"
        if name not in document.styles:
            continue
        style = document.styles[name]
        # Pandoc 的标题带有西文字体主题, Word 对主题的优先级高于同一样式中指定的字体名.
        for attribute in ("w:asciiTheme", "w:hAnsiTheme"):
            style.element.rPr.rFonts.attrib.pop(qn(attribute), None)
        style.font.bold = level <= 2
        style.font.italic = level >= 3
        style.paragraph_format.alignment = WD_ALIGN_PARAGRAPH.JUSTIFY
        style.paragraph_format.first_line_indent = Pt(0)
        # 三级标题以参考稿中的独立斜体段为样例, 保留 Word 大纲层级, 段前与普通正文相同.
        if level <= 2:
            style.paragraph_format.space_before = Pt(12)
        elif level >= 4:
            style.paragraph_format.space_before = Pt(9)
    _format_content_paragraphs(document, 2.0, 0, center_authors=False)
    # 在原有 6 磅段后距上加 24 磅，约为 12 磅双倍行距正文的一行。
    body_gap = Pt(30)
    previous_body = None
    previous_heading = False
    for paragraph in document.iter_inner_content():
        if not isinstance(paragraph, Paragraph):
            previous_body = None
            previous_heading = False
            continue
        style_name = paragraph.style.name
        is_heading = style_name.startswith("Heading ")
        is_body = (
            style_name in ("Body Text", "First Paragraph", "Normal")
            and bool(paragraph.text.strip())
            and not paragraph._p.xpath("./m:oMathPara | ./w:pPr/w:numPr")
        )
        if previous_body is not None and (is_body or is_heading):
            previous_body.paragraph_format.space_after = body_gap
        if previous_heading and is_heading:
            paragraph.paragraph_format.space_before = Pt(0)
        previous_body = paragraph if is_body else None
        previous_heading = is_heading
        if style_name == "Table Caption":
            paragraph.paragraph_format.keep_with_next = True
        if style_name == "Heading 2":
            text_runs = [run for run in paragraph.runs if run.text.strip()]
            # 整行斜体的二级标题沿用作者样稿的斜体外观，同时保留 Word 的二级大纲。
            if text_runs and all(run.italic is True for run in text_runs):
                paragraph.paragraph_format.space_before = Pt(0)
                for run in text_runs:
                    if run.bold is None:
                        run.bold = False
        for run in paragraph.runs:
            if run.font.name is None:
                run.font.name = "Times New Roman"
            if run.font.size is None:
                run.font.size = Pt(12)
            if style_name == "Table Caption":
                run.font.bold = True
                run.font.italic = False
        if style_name in ("Figure Caption", "Image Caption"):
            paragraph.paragraph_format.line_spacing = 1.0
    # 七列及以上的宽表使用紧凑单元格格式, 如并排展示两种受体下的三项指标, 防止正文缩进与双倍行距挤断数字.
    for table in document.tables:
        if len(table.columns) < 7:
            continue
        for row_index, row in enumerate(table.rows):
            row_properties = row._tr.get_or_add_trPr()
            if row_properties.find(qn("w:cantSplit")) is None:
                row_properties.append(OxmlElement("w:cantSplit"))
            for cell in row.cells:
                for paragraph in cell.paragraphs:
                    paragraph.alignment = WD_ALIGN_PARAGRAPH.LEFT
                    paragraph.paragraph_format.first_line_indent = Pt(0)
                    paragraph.paragraph_format.line_spacing = 1.0
                    paragraph.paragraph_format.space_before = Pt(0)
                    paragraph.paragraph_format.space_after = Pt(3)
                    # 短宽表整表随表注移动, 如两层表头加四行数据; 长表仍允许在完整行之间分页.
                    if len(table.rows) <= 8:
                        paragraph.paragraph_format.keep_with_next = row_index < len(table.rows) - 1
                    for run in paragraph.runs:
                        run.font.size = Pt(9)
    _layout_images(document, image_align, image_size)
    _fit_long_equations(document, 20)
    _repair_underbraces(document)
    body = document.element.body
    elements = list(body)
    if elements and elements[0].tag == qn("w:p"):
        first = elements[0]
        has_content = any(
            next(first.iter(qn(tag)), None) is not None
            for tag in ("w:t", "w:drawing", "m:oMath")
        )
        if not has_content:
            body.remove(first)
            elements.pop(0)

    for index in range(len(elements) - 2, -1, -1):
        if elements[index].tag != qn("w:tbl"):
            continue
        following = elements[index + 1]
        if following.tag != qn("w:p"):
            continue
        has_content = any(
            next(following.iter(qn(tag)), None) is not None
            for tag in ("w:t", "w:drawing", "m:oMath", "w:br")
        )
        if not has_content:
            body.remove(following)
            elements.pop(index + 1)

    def page_break_before(paragraph_element) -> None:
        properties = paragraph_element.find(qn("w:pPr"))
        if properties is None:
            properties = OxmlElement("w:pPr")
            paragraph_element.insert(0, properties)
        if properties.find(qn("w:pageBreakBefore")) is None:
            properties.append(OxmlElement("w:pageBreakBefore"))

    for index, element in enumerate(elements):
        if element.tag != qn("w:tbl"):
            continue
        previous = elements[index - 1] if index else None
        caption = None
        if previous is not None and previous.tag == qn("w:p"):
            style = previous.find(".//" + qn("w:pStyle"))
            if style is not None and style.get(qn("w:val")) == "TableCaption":
                caption = previous
        if caption is not None:
            page_break_before(caption)
        else:
            first_paragraph = element.find(".//" + qn("w:p"))
            if first_paragraph is not None:
                page_break_before(first_paragraph)
        for following in elements[index + 1:]:
            if following.tag == qn("w:p"):
                has_text = bool(following.findall(".//" + qn("w:t")))
                has_drawing = bool(following.findall(".//" + qn("w:drawing")))
                if not (has_text or has_drawing):
                    continue
                page_break_before(following)
                break
            if following.tag == qn("w:tbl"):
                break
    document.save(path)


def _apply_operation_layout(path: Path, reference: Path, image_align: str, image_size: str) -> None:
    """沿用 Operation 页框和标题层级, 形成适合通读的 Word 稿.

    表格单元格单倍行距、零首行缩进、3 pt 段后间距, 每行不拆跨页; 不修改单元格文字或 Nature 版式.
    """
    from docx import Document
    from docx.enum.style import WD_STYLE_TYPE
    from docx.enum.text import WD_ALIGN_PARAGRAPH
    from docx.oxml import OxmlElement
    from docx.oxml.ns import qn
    from docx.shared import Pt, RGBColor

    source = Document(reference)
    document = Document(path)
    # 本机 Word 模板可能只保留本地化样式编号; 补齐 Pandoc 写出的图注和字符样式依赖, 保留回转语义.
    for name in ("Body Text Char", "Verbatim Char"):
        if name not in document.styles:
            style = document.styles.add_style(name, WD_STYLE_TYPE.CHARACTER)
            style.base_style = document.styles["Default Paragraph Font"]
            if name == "Verbatim Char":
                style.font.name = "Courier New"
    if "Image Caption" not in document.styles:
        style = document.styles.add_style("Image Caption", WD_STYLE_TYPE.PARAGRAPH)
        style.base_style = document.styles["Caption"]
    document.styles["Image Caption"].font.italic = False
    example = source.sections[0]
    for section in document.sections:
        for property_name in (
            "page_width", "page_height", "top_margin", "bottom_margin",
            "left_margin", "right_margin", "header_distance", "footer_distance",
        ):
            setattr(section, property_name, getattr(example, property_name))
    for name in ("Normal", "Body Text", "First Paragraph"):
        if name not in document.styles:
            document.styles.add_style(name, WD_STYLE_TYPE.PARAGRAPH)
        style = document.styles[name]
        style.font.size = Pt(10.5)
        style.font.color.rgb = RGBColor(0, 0, 0)
        style.paragraph_format.line_spacing = 1.5
        style.paragraph_format.space_after = Pt(6)
        style.paragraph_format.first_line_indent = Pt(21)
        style.paragraph_format.alignment = WD_ALIGN_PARAGRAPH.JUSTIFY
    heading_rules = (
        (1, 22, 17, 16.5), (2, 16, 13, 13), (3, 14, 13, 10),
        (4, 12, 11, 8), (5, 11, 10, 7), (6, 10.5, 9, 6),
    )
    for level, size, before, after in heading_rules:
        name = f"Heading {level}"
        if name not in document.styles:
            document.styles.add_style(name, WD_STYLE_TYPE.PARAGRAPH)
        style = document.styles[name]
        style.font.size = Pt(size)
        style.font.bold = True
        style.font.italic = False
        style.font.color.rgb = RGBColor(0, 0, 0)
        style.paragraph_format.line_spacing = 1.25
        style.paragraph_format.space_before = Pt(before)
        style.paragraph_format.space_after = Pt(after)
        style.paragraph_format.first_line_indent = Pt(0)
        style.paragraph_format.keep_with_next = True
        style.paragraph_format.alignment = (
            WD_ALIGN_PARAGRAPH.CENTER if level == 1 else WD_ALIGN_PARAGRAPH.LEFT
        )
    _format_content_paragraphs(document, 1.5, 21, center_authors=True)
    # 表格单元格不继承正文两字首行缩进和 1.5 倍行距, 防止短标签及数值被挤成多行.
    for table in document.tables:
        wide_table = len(table.columns) >= 7
        for row_index, row in enumerate(table.rows):
            row_properties = row._tr.get_or_add_trPr()
            if row_properties.find(qn("w:cantSplit")) is None:
                row_properties.append(OxmlElement("w:cantSplit"))  # 保持同一比较记录的全部单元格在同页, 表头仍沿用现有跨页重复规则.
            for cell in row.cells:
                for paragraph in cell.paragraphs:
                    paragraph.paragraph_format.first_line_indent = Pt(0)
                    paragraph.paragraph_format.line_spacing = 1.0
                    paragraph.paragraph_format.space_after = Pt(3)
                    if wide_table:
                        paragraph.alignment = WD_ALIGN_PARAGRAPH.LEFT
                        paragraph.paragraph_format.space_before = Pt(0)
                        if len(table.rows) <= 8:
                            paragraph.paragraph_format.keep_with_next = row_index < len(table.rows) - 1
                        for run in paragraph.runs:
                            run.font.size = Pt(9)
    paragraphs = document.paragraphs
    for index, paragraph in enumerate(paragraphs):
        properties = paragraph._p.pPr
        is_table_caption = (properties is not None and properties.pStyle is not None
                            and properties.pStyle.val == "TableCaption")
        # 原生公式不计入 paragraph.text; 优先用图注样式识别, 避免公式图注回退为正文格式.
        is_figure_caption = paragraph.style.name in ("Figure Caption", "Image Caption")
        if not is_figure_caption and index and paragraphs[index - 1].text.strip() == "":
            descriptions = [item.get("descr", "").strip()
                            for item in paragraphs[index - 1]._p.xpath(".//wp:docPr")]
            is_figure_caption = bool(paragraph.text.strip() and paragraph.text.strip() in descriptions)
        if not (is_table_caption or is_figure_caption):
            continue
        paragraph.paragraph_format.first_line_indent = Pt(0)
        paragraph.paragraph_format.line_spacing = 1.0
        paragraph.paragraph_format.keep_together = True
        if is_table_caption:
            paragraph.paragraph_format.keep_with_next = True
        for run in paragraph.runs:
            run.font.name = "华文仿宋"
            run.font.size = Pt(9)
            run._r.get_or_add_rPr().rFonts.set(qn("w:eastAsia"), "华文仿宋")
    _remove_heading_numbering(document)
    _layout_images(document, image_align, image_size)
    _fit_long_equations(document, 19)
    _repair_underbraces(document)
    document.save(path)


def _ppt_caption_body(text: str, bold: bytearray) -> str:
    """合并作者粗体与段首面板编号的粗体；区间按原文字符计数。"""
    # 面板的列举及说明分隔符按常规字重排印，即使在 PPT 中与字母一起加粗。
    for separator in re.finditer(r"[,，、]", text):
        bold[separator.start()] = 0
    for panel in re.finditer(
        r"(?m)^[ \t]*([a-z](?:[ \t]*[-–][ \t]*[a-z])?(?:[ \t]*[,，、][ \t]*[a-z](?:[ \t]*[-–][ \t]*[a-z])?)*)(?=[,，、])",
        text,
    ):
        for label in re.finditer(r"[a-z](?:[ \t]*[-–][ \t]*[a-z])?", panel[1]):
            start = panel.start(1) + label.start()
            bold[start:start + len(label[0])] = b"\x01" * len(label[0])
    # 公式由 Pandoc 整体解析，不能在 TeX 字符中间插入样式标记。
    for formula in re.finditer(r"(?<!\\)(\$+)(?!\s)(.+?)(?<!\\)\1", text):
        if not all(bold[formula.start():formula.end()]):
            bold[formula.start():formula.end()] = bytes(len(formula[0]))
    pieces = []
    cursor = 0
    for span in re.finditer(b"\x01+", bold):
        pieces.extend((text[cursor:span.start()], '<span class="ppt-note-bold">',
                       text[span.start():span.end()], "</span>"))
        cursor = span.end()
    return "".join(pieces) + text[cursor:]


def markdown_to_word(source: Path, target: Path, bibliography: Path | None = None,
                     profile: str = "nature", reference: Path | None = None,
                     image_align: str = "center", image_size: str = "fit",
                     english: bool = False, *, citation_engine: str | None = None,
                     endnote_xml: Path = ENDNOTE_XML) -> None:
    """在 temp 中生成 Word 后发布; 默认用 EndNote, 显式提供 BibTeX 时沿用 Pandoc 入口."""
    pandoc = ensure_dependencies()
    from docx import Document
    from PIL import Image

    if image_align not in ("left", "center", "right"):
        raise ValueError(f"未知图片对齐方式：{image_align}")
    if image_size not in ("fit", "original"):
        raise ValueError(f"未知图片放置方式：{image_size}")
    if citation_engine is None:
        citation_engine = "pandoc" if bibliography is not None else "endnote"
    if citation_engine not in ("endnote", "pandoc"):
        raise ValueError(f"未知引用引擎：{citation_engine}")

    source = source.resolve()
    target = target.resolve()
    if source == target:
        raise ValueError("输入和输出不能是同一个文件。")
    TEMP_ROOT.mkdir(parents=True, exist_ok=True)
    with tempfile.TemporaryDirectory(prefix="manuscript_figures_", dir=TEMP_ROOT) as temporary:
        figure_root = Path(temporary)
        layout_reference = None
        if profile == "operation":
            reference = (reference or OPERATION_REFERENCE).resolve()
            if not reference.is_file():
                raise FileNotFoundError(f"找不到 Operation 版式文件：{reference}")
            layout_reference = _snapshot_operation_reference(reference, figure_root)
        elif profile != "nature":
            raise ValueError(f"未知 Word 版式：{profile}")
        figure_specs = {}
        figure_index = {}
        note_bold_ranges = {}
        figure_owners = {}
        deck_snapshots = {}
        rendered = {}
        export_requests = []
        source_text = source.read_text(encoding="utf-8")
        # 图名到 1 起始编号的映射, 按插图位置排序; Word 内改图后的来源注释也保留编号资格.
        definitions = [(match.start(), match.group(2).strip()) for match in PPT_FIGURE.finditer(source_text)]
        definitions.extend((match.start(), json.loads(match.group(1))["name"])
                           for match in PPT_EDITED_SOURCE.finditer(source_text))
        figure_numbers = {}
        for _, name in sorted(definitions):
            if name in figure_numbers:
                raise ValueError(f"同一图名不能重复插图：{name}；再次提及时使用 {{{{figref:{name}}}}}")
            figure_numbers[name] = len(figure_numbers) + 1
        preflight = _as_json(pandoc, source_text, PANDOC_INPUT)
        reference_numbers = {source: figure_numbers}
        _encode_references(preflight, _citation_keys(preflight), figure_numbers, source.parent, reference_numbers)
        pieces = []
        cursor = 0
        for match in PPT_FIGURE.finditer(source_text):
            ppt_label, figure_name = match.group(1), match.group(2).strip()
            if not re.fullmatch(r"[^\s|{},]+", figure_name):
                raise ValueError(f"PPT 图名无效：{figure_name!r}")
            if match.group(3) is not None and float(match.group(3)) <= 0:
                raise ValueError("PPT 图片显示宽度必须大于零, 如 width=5.6in")
            ppt_path = _resolve_source(ppt_label, source.parent)
            if ppt_path not in figure_index:
                snapshot = figure_root / f"deck_{len(deck_snapshots) + 1:06d}.pptx"
                shutil.copyfile(ppt_path, snapshot)
                deck_snapshots[ppt_path] = snapshot
                figure_index[ppt_path] = read_ppt_figures(snapshot, bold_ranges=note_bold_ranges)
                for name in figure_index[ppt_path]:
                    if name in figure_owners and figure_owners[name] != ppt_path:
                        raise ValueError(f"跨 PPT 图名重复：{name}，来自 {figure_owners[name]} 与 {ppt_path}")
                    figure_owners[name] = ppt_path
            if figure_name not in figure_index[ppt_path]:
                raise ValueError(f"PPT 图名不存在：{ppt_path} 中的 {figure_name}")
            page, caption = figure_index[ppt_path][figure_name]
            caption = caption.replace("\v", "\n")
            bold = bytearray(len(caption))
            for start, end in note_bold_ranges.get(figure_name, ()):
                bold[start:end] = b"\x01" * (end - start)
            # 独立的 ENGLISH: 或 ENGLISH：行分隔中文与英文图注; 匹配实际换行, 不匹配字面的 \\n.
            language_marker = re.search(r"(?:\A|(?<=[\r\n]))[ \t]*ENGLISH[:：][ \t]*(?:\r?\n|\r)", caption)
            if language_marker is not None:
                selected = slice(language_marker.end(), None) if english else slice(language_marker.start())
                caption, bold = caption[selected], bold[selected]
            start = len(caption) - len(caption.lstrip())
            caption, bold = caption.strip(), bold[start:len(caption.rstrip())]
            number = MANUAL_FIGURE_NUMBER.match(caption)
            if number:
                caption, bold = caption[number.end():], bold[number.end():]
            if caption:
                title_end = re.search(r"。|\.(?=\s|$)|\n", caption)
                split = title_end.end() if title_end else len(caption)
                body = _ppt_caption_body(caption[split:], bold[split:])
                caption = f"**Fig. {figure_numbers[figure_name]} | {caption[:split]}**{body}"
            if not caption:
                print(f"提示：{ppt_path} 第 {page} 页备注为空，Word 中不会生成该图的图注。", file=sys.stderr)
            figure_key = (ppt_path, figure_name)
            if figure_key not in rendered:
                image = figure_root / f"figure_{len(rendered) + 1:06d}.png"
                rendered[figure_key] = image
                export_requests.append((deck_snapshots[ppt_path], page, image))
            image = rendered[figure_key]
            token = f"MDPPTFIGTOKEN{len(figure_specs) + 1:06d}"
            figure_specs[token] = {
                "path": ppt_label, "resolved": str(ppt_path), "name": figure_name,
                "caption": caption, "image": image.as_posix(),
            }
            if match.group(3) is not None:
                figure_specs[token]["display_width"] = match.group(3) + "in"
            pieces.extend((source_text[cursor:match.start()], f"\n\n{token}\n\n"))
            cursor = match.end()
        export_ppt_figures(export_requests, TEMP_ROOT)
        image_widths = {}
        for image in rendered.values():
            with Image.open(image) as bitmap:
                image_widths[image.as_posix()] = min(5.8, 7.4 * bitmap.width / bitmap.height)
        for spec in figure_specs.values():
            spec["width"] = image_widths[spec["image"]]
        pieces.append(source_text[cursor:])
        expanded_source = "".join(pieces)
        if re.search(r"(?m)^[ \t]*\{\{pptfig:", expanded_source):
            raise ValueError('PPT 图集引用格式无效；应独立成行写 {{pptfig:"PPT路径"|图名}}')
        text, tables = _prepare_markdown(expanded_source, source.parent)
        document = _as_json(pandoc, text, PANDOC_INPUT, [f"--resource-path={source.parent}"])
        _insert_tables(document, tables, pandoc)
        replacements = []
        recognized_figures = set()
        sized_edited_figures = False
        edited_origin = None
        for block in document["blocks"]:
            if block.get("t") == "Div" and "ppt-figure-caption" in block["c"][0][1]:
                figure_name = dict(block["c"][0][2]).get("figure-name")
                if figure_name in figure_numbers:
                    caption_document = {"pandoc-api-version": document["pandoc-api-version"], "meta": {}, "blocks": block["c"][1]}
                    caption_text = run_pandoc(pandoc, json.dumps(caption_document, ensure_ascii=False), "json", PANDOC_OUTPUT, ["--wrap=none"])
                    caption_text = re.sub(r"(?m)^(\*{0,2}Fig\.\s*)\d+(\s*\\?\|)",
                                          rf"\g<1>{figure_numbers[figure_name]}\g<2>", caption_text)
                    block["c"][1] = _as_json(pandoc, caption_text, PANDOC_INPUT)["blocks"]
            if block.get("t") == "RawBlock" and block["c"][0] == "html":
                edited_match = PPT_EDITED_COMMENT.fullmatch(block["c"][1].strip())
                if edited_match:
                    edited_origin = json.loads(edited_match.group(1))
                    continue
            if edited_origin is not None:
                image_nodes = []
                pending = [block]
                while pending:
                    item = pending.pop()
                    if isinstance(item, dict):
                        if item.get("t") == "Image":
                            image_nodes.append(item)
                        elif "c" in item:
                            pending.append(item["c"])
                    elif isinstance(item, list):
                        pending.extend(reversed(item))
                if len(image_nodes) != 1:
                    raise ValueError("pptfig-edited 来源注释后必须紧跟一张图片")
                origin_path = Path(edited_origin["path"].replace("\\", "/"))
                resolved_origin = origin_path if origin_path.is_absolute() else source.parent / origin_path
                metadata = {"path": edited_origin["path"], "resolved": str(resolved_origin.resolve()), "name": edited_origin["name"]}
                if "display_width" in edited_origin:
                    metadata["display_width"] = edited_origin["display_width"]
                    sized_edited_figures = True
                if block.get("t") == "Figure" and block["c"][1][1]:
                    caption_document = {"pandoc-api-version": document["pandoc-api-version"], "meta": {}, "blocks": block["c"][1][1]}
                    caption_text = run_pandoc(pandoc, json.dumps(caption_document, ensure_ascii=False), "json", PANDOC_OUTPUT, ["--wrap=none"])
                    caption_text = re.sub(r"(?m)^(\*{0,2}Fig\.\s*)\d+(\s*\\?\|)",
                                          rf"\g<1>{figure_numbers[edited_origin['name']]}\g<2>", caption_text)
                    block["c"][1][1] = _as_json(pandoc, caption_text, PANDOC_INPUT)["blocks"]
                    image_nodes[0]["c"][1] = block["c"][1][1][0]["c"]
                marker = base64.urlsafe_b64encode(zlib.compress(json.dumps(metadata, ensure_ascii=False).encode("utf-8"))).decode("ascii").rstrip("=")
                image_nodes[0]["c"][2][1] = PPT_EDITED_TITLE_PREFIX + marker
                edited_origin = None
            inlines = block.get("c") if block.get("t") in ("Para", "Plain") else None
            token = inlines[0].get("c") if isinstance(inlines, list) and len(inlines) == 1 and inlines[0].get("t") == "Str" else None
            if token not in figure_specs:
                replacements.append(block)
                continue
            spec = figure_specs[token]
            recognized_figures.add(token)
            caption_blocks = _as_json(pandoc, spec["caption"], PANDOC_INPUT)["blocks"] if spec["caption"] else []
            caption_blocks = _walk_nodes(caption_blocks, lambda node: (
                {"t": "Strong", "c": node["c"][1]}
                if node.get("t") == "Span" and node["c"][0][1] == ["ppt-note-bold"] else node
            ))
            alt = caption_blocks[0]["c"] if caption_blocks and caption_blocks[0]["t"] in ("Para", "Plain") else []
            replacements.append({
                "t": "Figure", "c": [
                    ["", [], []], [None, caption_blocks],
                    [{"t": "Plain", "c": [{"t": "Image", "c": [
                        ["", [], [["width", f"{spec['width']:.3f}in"]]], alt,
                        [spec["image"], token],
                    ]}]}],
                ],
            })
        if edited_origin is not None:
            raise ValueError("pptfig-edited 来源注释后缺少图片")
        if recognized_figures != set(figure_specs):
            raise ValueError("PPT 图集引用必须是正文中独立成行的指令，不能写在代码块或其他块内")
        document["blocks"] = replacements
        _split_softbreak_paragraphs(document)
        _remove_duplicate_captions(document)
        # 显式标记的三线表保存源稿列宽、表头和组标题位置; 普通表保持各版式的原规则.
        table_layouts = []
        pending = list(reversed(document["blocks"]))
        while pending:
            node = pending.pop()
            if isinstance(node, list):
                pending.extend(reversed(node))
            elif isinstance(node, dict):
                if node.get("t") == "Div" and "table-note" in node["c"][0][1]:
                    node["c"][0][2].append(["custom-style", TABLE_NOTE_STYLE])
                elif node.get("t") == "Div" and "ppt-figure-caption" in node["c"][0][1]:
                    node["c"][0][2].append(["custom-style", "Image Caption"])
                if node.get("t") == "Table":
                    layout = None
                    if dict(node["c"][0][2]).get("layout") == "booktabs":
                        rows = list(node["c"][3][1])
                        for body in node["c"][4]:
                            rows.extend(body[2] + body[3])
                        rows.extend(node["c"][5][1])
                        layout = {
                            "headers": len(node["c"][3][1]),
                            "groups": [index for index, row in enumerate(rows) if "table-group" in row[0][1]],
                            "widths": [width.get("c", 0) for _, width in node["c"][2]],
                        }
                        options = dict(node["c"][0][2])
                        for option in ("outline", "col-rules", "pagination", "page-break"):
                            if option in options:
                                layout[option] = options[option]
                        if any("table-divider" in row[0][1] for row in rows):
                            layout["dividers"] = [index for index, row in enumerate(rows) if "table-divider" in row[0][1]]
                    table_layouts.append(layout)
                if "c" in node:
                    pending.append(node["c"])
        original = copy.deepcopy(document) if citation_engine == "pandoc" else None
        if citation_engine == "endnote":
            endnote_replacements = prepare_citations(document, endnote_xml.resolve())
            if endnote_replacements:
                # 导师样稿在 EndNote 文献表上方使用独立的 References 标题。
                document["blocks"].append({
                    "t": "Div", "c": [
                        ["", [], [["custom-style", BIBLIOGRAPHY_STYLE]]],
                        [{"t": "Para", "c": [{"t": "Strong", "c": [{"t": "Str", "c": "References"}]}]}],
                    ],
                })
        keys = _citation_keys(document)
        _encode_references(document, keys, figure_numbers, source.parent, reference_numbers)
        if citation_engine == "pandoc":
            bib = bibliography.resolve() if bibliography else source.parent / "references.bib"
            _append_bibliography(document, original, pandoc, bib, keys)
        target.parent.mkdir(parents=True, exist_ok=True)
        completed_word = figure_root / "completed.docx"
        options = ["--standalone", f"--resource-path={source.parent}"]
        if layout_reference is not None:
            options.append(f"--reference-doc={layout_reference}")
        run_pandoc(pandoc, json.dumps(document, ensure_ascii=False), "json", "docx", options, completed_word)
        if profile == "operation":
            _apply_operation_layout(completed_word, layout_reference, image_align, image_size)
        else:
            _apply_nature_layout(completed_word, image_align, image_size)
        if any(layout is not None for layout in table_layouts):
            from docx.enum.table import WD_CELL_VERTICAL_ALIGNMENT
            from docx.enum.text import WD_ALIGN_PARAGRAPH
            from docx.oxml import OxmlElement
            from docx.oxml.ns import qn
            from docx.shared import Pt
            from docx.table import _Cell

            word = Document(completed_word)
            for table, layout in zip(word.tables, table_layouts):
                if layout is None:
                    continue
                if layout.get("page-break") == "before":
                    # 在表题前起新页, 让短表完整呈现, 不给格内段落增加分页标记.
                    preceding = table._tbl.getprevious()
                    if preceding is not None and preceding.tag == qn("w:p"):
                        caption = next((paragraph for paragraph in word.paragraphs if paragraph._p is preceding), None)
                        style = preceding.find(".//" + qn("w:pStyle"))
                        if caption is not None and style is not None and style.get(qn("w:val")) == "TableCaption":
                            caption.paragraph_format.page_break_before = True
                properties = table._tbl.tblPr
                for tag in ("tblStyle", "tblLook", "tblBorders", "tblCellMar", "tblLayout", "tblDescription"):
                    for old in properties.findall(qn("w:" + tag)):
                        properties.remove(old)
                marker = OxmlElement("w:tblDescription")
                marker.set(qn("w:val"), BOOKTABS_DESCRIPTION_PREFIX + json.dumps(layout, separators=(",", ":")))
                properties.append(marker)
                borders = OxmlElement("w:tblBorders")
                for edge in ("top", "bottom", "left", "right", "insideH", "insideV"):
                    border = OxmlElement("w:" + edge)
                    border.set(qn("w:val"), "single" if edge in ("top", "bottom") or layout.get("outline") == "box" and edge in ("left", "right") else "nil")
                    border.set(qn("w:sz"), "6")
                    border.set(qn("w:color"), "000000")
                    borders.append(border)
                properties.append(borders)
                table.autofit = False
                section = word.sections[0]
                available_width = section.page_width - section.left_margin - section.right_margin
                proportions = layout["widths"]
                if not sum(proportions):
                    proportions = [1 / len(table.columns)] * len(table.columns)
                column_widths = [int(available_width * proportion / sum(proportions)) for proportion in proportions]
                column_rules = {int(column) for column in layout.get("col-rules", "").split(",") if column}
                for column, width in zip(table.columns, column_widths):
                    column.width = width
                for row_index, row in enumerate(table.rows):
                    row_properties = row._tr.get_or_add_trPr()
                    if row_properties.find(qn("w:cantSplit")) is None:
                        row_properties.append(OxmlElement("w:cantSplit"))
                    column_index = 0
                    for cell_element in row._tr.tc_lst:
                        cell = _Cell(cell_element, table)
                        span = cell._tc.grid_span
                        cell.width = sum(column_widths[column_index:column_index + span])
                        cell.vertical_alignment = WD_CELL_VERTICAL_ALIGNMENT.CENTER
                        cell_properties = cell._tc.get_or_add_tcPr()
                        for tag in ("shd", "tcBorders", "tcMar", "noWrap"):
                            for old in cell_properties.findall(qn("w:" + tag)):
                                cell_properties.remove(old)
                        cell_properties.append(OxmlElement("w:noWrap"))
                        margins = OxmlElement("w:tcMar")
                        for edge, value in (("top", 30), ("bottom", 30), ("left", 45), ("right", 45)):
                            margin = OxmlElement("w:" + edge)
                            margin.set(qn("w:w"), str(value))
                            margin.set(qn("w:type"), "dxa")
                            margins.append(margin)
                        cell_properties.append(margins)
                        rule = ("bottom" if row_index == layout["headers"] - 1 else
                                "top" if row_index in layout["groups"] and row_index > layout["headers"] or row_index in layout.get("dividers", []) else None)
                        # 仅在明确的受体/条件组边界画竖线, 如第 2 与第 6 列之后.
                        edges = ([rule] if rule is not None else []) + (["right"] if column_index + span in column_rules else [])
                        if edges:
                            cell_borders = OxmlElement("w:tcBorders")
                            for edge in edges:
                                border = OxmlElement("w:" + edge)
                                border.set(qn("w:val"), "single")
                                border.set(qn("w:sz"), "4")
                                border.set(qn("w:color"), "000000")
                                cell_borders.append(border)
                            cell_properties.append(cell_borders)
                        for paragraph in cell.paragraphs:
                            paragraph.alignment = WD_ALIGN_PARAGRAPH.LEFT if column_index == 0 else WD_ALIGN_PARAGRAPH.CENTER
                            paragraph.paragraph_format.first_line_indent = Pt(0)
                            paragraph.paragraph_format.line_spacing = 1.0
                            paragraph.paragraph_format.space_before = Pt(0)
                            paragraph.paragraph_format.space_after = Pt(0)
                            paragraph.paragraph_format.keep_with_next = layout.get("pagination") != "rows"
                            if layout.get("pagination") == "rows":
                                # 允许按完整表行分页, 清除 Word 编辑视图中的段落分页标记.
                                paragraph.paragraph_format.keep_together = False
                                paragraph.paragraph_format.page_break_before = False
                            for run in paragraph.runs:
                                run.font.name = "Times New Roman"
                                run.font.size = Pt(10)
                                if row_index < layout["headers"]:
                                    run.font.bold = False
                        # 原生公式的字号写入数学文字节点, 防止 PRAUC 表头回退到正文的 12 pt.
                        for math_run in cell_element.iter(qn("m:r")):
                            run_properties = math_run.find(qn("w:rPr"))
                            if run_properties is None:
                                run_properties = OxmlElement("w:rPr")
                                math_run.insert(1 if math_run.find(qn("m:rPr")) is not None else 0, run_properties)
                            for tag in ("sz", "szCs"):
                                size = run_properties.find(qn("w:" + tag))
                                if size is None:
                                    size = OxmlElement("w:" + tag)
                                    run_properties.append(size)
                                size.set(qn("w:val"), "20")
                        column_index += span
                following = table._tbl.getnext()
                note = None
                if following is not None and following.tag == qn("w:p"):
                    note = next((paragraph for paragraph in word.paragraphs if paragraph._p is following), None)
                has_note = note is not None and note.style.name == TABLE_NOTE_STYLE
                for cell in table.rows[-1].cells:
                    for paragraph in cell.paragraphs:
                        paragraph.paragraph_format.keep_with_next = has_note and layout.get("pagination") != "rows"
                if has_note:
                    note.paragraph_format.page_break_before = False
                    note.paragraph_format.first_line_indent = Pt(0)
                    note.paragraph_format.line_spacing = 1.0
                    note.paragraph_format.space_before = Pt(4)
                    note.paragraph_format.space_after = Pt(6)
                    note.paragraph_format.keep_together = True
                    note.paragraph_format.keep_with_next = False
                    for run in note.runs:
                        run.font.name = "Times New Roman"
                        run.font.size = Pt(9)
                    for math_run in following.iter(qn("m:r")):
                        run_properties = math_run.find(qn("w:rPr"))
                        if run_properties is None:
                            run_properties = OxmlElement("w:rPr")
                            math_run.insert(1 if math_run.find(qn("m:rPr")) is not None else 0, run_properties)
                        for tag in ("sz", "szCs"):
                            size = run_properties.find(qn("w:" + tag))
                            if size is None:
                                size = OxmlElement("w:" + tag)
                                run_properties.append(size)
                            size.set(qn("w:val"), "18")
            word.save(completed_word)
        if figure_specs or sized_edited_figures:
            from docx.oxml.ns import qn
            from docx.shared import Inches
            from lxml import etree

            word = Document(completed_word)
            marked = set()
            paragraphs = {id(paragraph._p): paragraph for paragraph in word.paragraphs}
            for shape in word.inline_shapes:
                properties = shape._inline.docPr
                token = properties.get("title")
                if token in figure_specs:
                    metadata = {key: figure_specs[token][key] for key in ("path", "resolved", "name")}
                    prefix = PPT_TITLE_PREFIX
                    if "display_width" in figure_specs[token]:
                        metadata["display_width"] = figure_specs[token]["display_width"]
                elif token and token.startswith(PPT_EDITED_TITLE_PREFIX):
                    encoded = token[len(PPT_EDITED_TITLE_PREFIX):]
                    metadata = json.loads(zlib.decompress(base64.urlsafe_b64decode(encoded + "=" * (-len(encoded) % 4))))
                    if "display_width" not in metadata:
                        continue
                    prefix = PPT_EDITED_TITLE_PREFIX
                else:
                    continue
                paragraph_element = shape._inline.getparent()
                while paragraph_element is not None and paragraph_element.tag != qn("w:p"):
                    paragraph_element = paragraph_element.getparent()
                caption_paragraphs = []
                following = paragraph_element.getnext() if paragraph_element is not None else None
                while following is not None and following.tag == qn("w:p"):
                    caption = paragraphs.get(id(following))
                    if caption is None or caption.style.name not in ("Figure Caption", "Image Caption"):
                        break
                    caption_paragraphs.append(caption)
                    following = following.getnext()
                if "display_width" in metadata:
                    if prefix == PPT_TITLE_PREFIX:
                        display_width = metadata["display_width"]
                        width = Inches(float(display_width[:-2]))
                        section = word.sections[0]
                        if width > section.page_width - section.left_margin - section.right_margin:
                            raise ValueError(f"PPT 图片显示宽度超过版心: {display_width}")
                        shape.height = round(shape.height * width / shape.width)
                        shape.width = width
                    if paragraph_element is not None:
                        image_paragraph = paragraphs.get(id(paragraph_element))
                        if image_paragraph is not None:
                            image_paragraph.paragraph_format.keep_with_next = bool(caption_paragraphs)
                        for index, caption in enumerate(caption_paragraphs):
                            caption.paragraph_format.keep_together = True
                            caption.paragraph_format.keep_with_next = index < len(caption_paragraphs) - 1
                # 最终 Word 图注基线同时保留文字、原生数学和格式; 作者修改任一段后不恢复旧 PPT 指令.
                metadata["caption_markup"] = [etree.tostring(caption._p, method="c14n", exclusive=True).decode("utf-8")
                                              for caption in caption_paragraphs]
                metadata["markup"] = picture_markup(shape._inline)
                encoded = base64.urlsafe_b64encode(zlib.compress(json.dumps(metadata, ensure_ascii=False).encode("utf-8"))).decode("ascii").rstrip("=")
                properties.set("title", prefix + encoded)
                if token in figure_specs:
                    marked.add(token)
            if marked != set(figure_specs):
                raise RuntimeError(f"Word 图片标记不完整：{sorted(set(figure_specs) - marked)}")
            word.save(completed_word)
        if citation_engine == "endnote" and endnote_replacements:
            cited_word = figure_root / "with_endnote.docx"
            write_citations(completed_word, cited_word, endnote_replacements)
            os.replace(cited_word, completed_word)
        with ZipFile(completed_word) as package:
            damaged_member = package.testzip()
        if damaged_member is not None:
            raise RuntimeError(f"生成的 Word 压缩包损坏：{damaged_member}")
        try:
            for attempt in range(3):
                try:
                    os.replace(completed_word, target)
                    break
                except OSError as error:
                    if error.errno == errno.EXDEV:
                        shutil.copy2(completed_word, target)
                        break
                    if attempt == 2 or error.errno not in (errno.EACCES, errno.EPERM, errno.EINVAL):
                        raise
                    time.sleep(0.5)
        except OSError as error:
            pending_word = TEMP_ROOT / f"pending_{figure_root.name}.docx"
            shutil.move(completed_word, pending_word)
            raise RuntimeError(
                f"无法写入目标 Word：{target}\n完整 Word 已保留在：{pending_word}\n"
                "请关闭占用目标文件的 Word 窗口，或用 --output 指定另一个文件名。"
            ) from error


def _remove_generated_styles(document: dict, citation_markers: dict[str, str], target_directory: Path) -> None:
    """恢复文献与图引用; target_directory 是回转 Markdown 目录, 外稿路径相对该目录重算."""
    counter = [0]

    def clean(value):
        if isinstance(value, list):
            output = []
            for item in value:
                cleaned = clean(item)
                if (isinstance(item, dict) and item.get("t") in ("Div", "Span")
                        and isinstance(cleaned, list)):
                    output.extend(cleaned)
                elif cleaned is not None or not isinstance(item, dict):
                    output.append(cleaned)
            return output
        if not isinstance(value, dict):
            return value
        kind = value.get("t")
        if kind == "Div":
            attrs, blocks = value["c"]
            style = dict(attrs[2]).get("custom-style", "")
            if style == BIBLIOGRAPHY_STYLE:
                return None
            if style == TABLE_NOTE_STYLE:
                return {"t": "Div", "c": [["", ["table-note"], []], clean(blocks)]}
            if style in FRONT_MATTER_STYLES:
                # 保留 Word 中的实际文字及语义样式, 使回转稿再次编译时仍能识别四种开头段落.
                return {"t": "Div", "c": [["", [], [["custom-style", style]]], clean(blocks)]}
            return clean(blocks)
        if kind == "Span":
            attrs, inlines = value["c"]
            style = dict(attrs[2]).get("custom-style", "")
            prefix = next((prefix for prefix in (CITATION_STYLE_PREFIX, FIGURE_REFERENCE_STYLE_PREFIX)
                           if style.startswith(prefix)), None)
            if prefix is not None:
                encoded = style[len(prefix):]
                padding = "=" * (-len(encoded) % 4)
                literal = zlib.decompress(base64.urlsafe_b64decode(encoded + padding)).decode("utf-8")
                if prefix == FIGURE_REFERENCE_STYLE_PREFIX and literal.startswith('{"'):
                    origin = json.loads(literal)
                    try:
                        relative = os.path.relpath(origin['source'], target_directory).replace(os.sep, '/')
                    except ValueError:
                        # 跨盘无法表示相对路径, 沿用已有 PPT 回转规则保留绝对路径.
                        relative = origin['source']
                    reference = FIGURE_REFERENCE.fullmatch(origin['literal'])
                    panels = '|' + reference.group(3) if reference.group(3) else ''
                    literal = '{{' + relative + '|figref:' + reference.group(2) + panels + '}}'
                counter[0] += 1
                token = f"MDCITATIONTOKEN{counter[0]:06d}"
                citation_markers[token] = literal
                return {"t": "Str", "c": token}
            return clean(inlines)
        if "c" in value:
            value["c"] = clean(value["c"])
        if kind in ("Table", "Figure"):
            value["c"][0][2] = [entry for entry in value["c"][0][2] if entry[0] != "custom-style"]
        return value

    document["blocks"] = clean(document["blocks"])


def _export_images(document: dict, media_root: Path, destination: Path) -> dict[str, str]:
    image_markers = {}
    images_dir = destination.parent / "manuscript_assets" / "images"

    def export(node: dict):
        if node.get("t") != "Image":
            return node
        source_name = node["c"][2][0]
        candidate = Path(source_name)
        if not candidate.is_file():
            candidate = media_root / source_name
        if not candidate.is_file():
            candidate = media_root / Path(source_name).name
        if not candidate.is_file():
            raise FileNotFoundError(f"无法从 Word 提取图片：{source_name}")
        payload = candidate.read_bytes()
        suffix = candidate.suffix.lower() or ".png"
        images_dir.mkdir(parents=True, exist_ok=True)
        exported = next(
            (item for item in sorted(images_dir.glob(f"image_*{suffix}"))
             if item.read_bytes() == payload),
            None,
        )
        if exported is None:
            number = 1
            while (images_dir / f"image_{number:06d}{suffix}").exists():
                number += 1
            exported = images_dir / f"image_{number:06d}{suffix}"
            shutil.copyfile(candidate, exported)
        token = f"MDIMAGETOKEN{len(image_markers) + 1:06d}"
        image_markers[token] = f'&&"{exported.resolve().as_posix()}"'
        node["c"][2][0] = token
        return node

    document["blocks"] = _walk_nodes(document["blocks"], export)
    return image_markers


def _normalize_equation_spacing(document: dict) -> None:
    """规范 Word 回读中的范数定界符、空集以及混进黑板体的标点."""
    def normalize(node: dict):
        if node.get("t") != "Math":
            return node
        expression = node["c"][1]
        expression = re.sub(
            r"(\\(?:left|right)\.)\s+(?:\\\s+)+(?=\\parallel)",
            r"\1 ", expression,
        )
        expression = re.sub(
            r"(\\(?:left|right)\.)(?:\s*\\\s*)*\\parallel\s*",
            r"\1\\parallel", expression,
        )
        # Word 的双竖线定界符回读时可被拆成隐形定界符与普通的平行符号.
        expression = re.sub(
            r"\\left\.\s*\\parallel\s*(.*?)\s*\\right\.\s*\\parallel",
            lambda match: r"\left\lVert " + match.group(1) + r" \right\rVert", expression,
        )
        expression = re.sub(r"\\varnothing\b", r"\\emptyset", expression)
        expression = re.sub(r"\\mathbb\{([=()\s]+)([A-Z])\}", r"\1\\mathbb{\2}", expression)
        expression = re.sub(r"(\\parallel)\s+(?=\\mathbf)", r"\1", expression)
        expression = re.sub(r"(\\right\.)(?:\s*\\\s*)+$", r"\1", expression)
        node["c"][1] = expression
        return node

    document["blocks"] = _walk_nodes(document["blocks"], normalize)


def _normalize_group_char_underbraces(document: dict) -> None:
    """将 Word 伸展下括号回读为稳定的 LaTeX underbrace 写法."""
    def braced(source: str, position: int) -> tuple[str, int] | None:
        if position >= len(source) or source[position] != "{":
            return None
        depth = 0
        for index in range(position, len(source)):
            if source[index] == "{":
                depth += 1
            elif source[index] == "}":
                depth -= 1
                if depth == 0:
                    return source[position + 1:index], index + 1
        return None

    def replacement(source: str, position: int) -> tuple[str, int] | None:
        label = braced(source, position + len(r"\underset"))
        if label is None:
            return None
        body = braced(source, label[1])
        if body is None or not body[0].startswith(r"\overset"):
            return None
        upper = braced(body[0], len(r"\overset"))
        if upper is None:
            return None
        base = braced(body[0], upper[1])
        if base is None:
            return None
        value = base[0]
        if value == "︸":
            return r"\underbrace{" + upper[0] + "}_{" + label[0] + "}", body[1]
        while value.startswith(r"\overset{}"):
            nested = braced(value, len(r"\overset{}"))
            if nested is None:
                return None
            value = nested[0]
        if not value.startswith(r"\underbrace"):
            return None
        brace = braced(value, len(r"\underbrace"))
        if brace is None or brace[0] or brace[1] != len(value):
            return None
        return r"\underbrace{" + upper[0] + "}_{" + label[0] + "}", body[1]

    def normalize(node: dict):
        if node.get("t") != "Math":
            return node
        source = node["c"][1]
        output = []
        cursor = 0
        while True:
            position = source.find(r"\underset", cursor)
            if position < 0:
                output.append(source[cursor:])
                break
            output.append(source[cursor:position])
            parsed = replacement(source, position)
            if parsed is None:
                output.append(r"\underset")
                cursor = position + len(r"\underset")
            else:
                output.append(parsed[0])
                cursor = parsed[1]
        node["c"][1] = "".join(output)
        return node

    document["blocks"] = _walk_nodes(document["blocks"], normalize)


def _normalize_markdown_spacing(markdown: str) -> str:
    """让回读 Markdown 的段落留一个空行,管道表格各行保持相邻."""
    lines = markdown.splitlines()
    output = []
    in_fence = False
    for index, line in enumerate(lines):
        if re.match(r"^\s*(```|~~~)", line):
            in_fence = not in_fence
        if line.strip() or in_fence:
            output.append(line)
            continue
        previous = next((item for item in reversed(output) if item.strip()), "")
        following = next((item for item in lines[index + 1:] if item.strip()), "")
        if (previous.strip().startswith("|") and previous.strip().endswith("|")
                and following.strip().startswith("|") and following.strip().endswith("|")):
            continue
        if output and output[-1].strip():
            output.append("")
    return "\n".join(output).rstrip() + "\n"


def same_image_pixels(left: bytes, right: bytes) -> bool:
    """比较实际RGBA像素, 允许同一图片采用不同PNG压缩或无关元数据编码.

    图片尺寸、颜色或透明度任一改变都不相等; 不能以视觉相似度放宽作者图片编辑的保护.
    """
    from PIL import Image
    with Image.open(BytesIO(left)) as first, Image.open(BytesIO(right)) as second:
        return first.size == second.size and first.convert('RGBA').tobytes() == second.convert('RGBA').tobytes()


def _comparable_caption(markup: str, style, document) -> bytes:
    """比较 Word 保存前后的图注, 合并同样式文字运行并忽略等于继承值的直接格式."""
    from docx.oxml.ns import qn
    from lxml import etree

    caption = etree.fromstring(markup.encode("utf-8"))
    defaults = document.styles.element.find("./" + qn("w:docDefaults") + "/" + qn("w:rPrDefault") + "/" + qn("w:rPr"))
    style_chain = []
    while style is not None:
        style_chain.append(style)
        style = style.base_style
    fonts = {}
    size = None
    inherited_indent = 0
    run_defaults = [defaults] + [item.element.find(qn("w:rPr")) for item in reversed(style_chain)]
    for properties in run_defaults:
        if properties is None:
            continue
        family = properties.find(qn("w:rFonts"))
        if family is not None:
            fonts.update(family.attrib)
        point_size = properties.find(qn("w:sz"))
        if point_size is not None:
            size = point_size.get(qn("w:val"))
    for item in reversed(style_chain):
        first_line = item.paragraph_format.first_line_indent
        if first_line is not None:
            inherited_indent = first_line.twips
    indent = caption.find("./" + qn("w:pPr") + "/" + qn("w:ind"))
    if indent is not None and dict(indent.attrib) == {qn("w:firstLine"): str(inherited_indent)}:
        indent.getparent().remove(indent)
    math_pr = document.settings.element.find(qn("m:mathPr"))
    math_font = math_pr.find(qn("m:mathFont")) if math_pr is not None else None
    math_font_name = math_font.get(qn("m:val")) if math_font is not None else "Cambria Math"
    for node in list(caption.iter()):
        if node.tag == qn("w:proofErr"):
            node.getparent().remove(node)
            continue
        for name in list(node.attrib):
            if (name.startswith(qn("w:rsid")) or name in {qn("w14:paraId"), qn("w14:textId")}
                    or name == "{http://www.w3.org/XML/1998/namespace}space"):
                del node.attrib[name]
        if node.tag != qn("w:rPr"):
            continue
        font = node.find(qn("w:rFonts"))
        if font is not None:
            expected = fonts
            if node.getparent().tag == qn("m:r"):
                expected = {qn("w:ascii"): math_font_name, qn("w:hAnsi"): math_font_name}
            if all(expected.get(name) == value for name, value in font.attrib.items()):
                node.remove(font)
        point_size = node.find(qn("w:sz"))
        if point_size is not None and point_size.get(qn("w:val")) == size:
            node.remove(point_size)
        if not len(node) and not node.attrib:
            node.getparent().remove(node)
    run_tags = {qn("w:r"): qn("w:t"), qn("m:r"): qn("m:t")}
    for parent in list(caption.iter()):
        previous = None
        for run in list(parent):
            text_tag = run_tags.get(run.tag)
            if text_tag is None or run.attrib or len(run.findall(text_tag)) != 1:
                previous = None
                continue
            properties = [node for node in run if node.tag != text_tag]
            if any(node.tag not in {qn("w:rPr"), qn("m:rPr")} for node in properties):
                previous = None
                continue
            signature = (run.tag, tuple(etree.tostring(node, method="c14n", exclusive=True) for node in properties))
            if previous is not None and previous[1] == signature:
                keep = previous[0].find(text_tag)
                keep.text = (keep.text or "") + (run.findtext(text_tag) or "")
                parent.remove(run)
            else:
                previous = (run, signature)
    return etree.tostring(caption, method="c14n", exclusive=True)


def word_to_markdown(source: Path, target: Path, *, endnote_xml: Path = ENDNOTE_XML) -> None:
    """把 Word 的正文、公式、图表和文献引用写回 Markdown."""
    pandoc = ensure_dependencies()
    from docx import Document
    from docx.oxml.ns import qn
    from lxml import etree
    source = source.resolve()
    target = target.resolve()
    if source == target:
        raise ValueError("输入和输出不能是同一个文件。")
    TEMP_ROOT.mkdir(parents=True, exist_ok=True)
    with tempfile.TemporaryDirectory(prefix="manuscript_media_", dir=TEMP_ROOT) as temporary:
        media_root = Path(temporary)
        source_word = Document(source)
        pandoc_source = source
        if any((description is not None and description.get(qn("w:val"), "").startswith(BOOKTABS_DESCRIPTION_PREFIX))
               for table in source_word.tables for description in [table._tbl.tblPr.find(qn("w:tblDescription"))]):
            # Pandoc 会把表格说明拼入表题; 只在临时解析副本中去除本工具的来源标记.
            parsed_word = Document(source)
            for table in parsed_word.tables:
                description = table._tbl.tblPr.find(qn("w:tblDescription"))
                if description is not None and description.get(qn("w:val"), "").startswith(BOOKTABS_DESCRIPTION_PREFIX):
                    table._tbl.tblPr.remove(description)
            pandoc_source = media_root / "source_without_layout_metadata.docx"
            parsed_word.save(pandoc_source)
        pandoc_source, endnote_markers = read_citations(
            pandoc_source, media_root / "source_with_citation_tokens.docx", endnote_xml.resolve(),
        )
        document = _as_json(
            pandoc, "", "docx+styles",
            [str(pandoc_source), f"--extract-media={media_root}"],
        )
        # 保留 Word 图注段的 AST 身份, 之后只合并或消费这些段, 不按数量跳过正文.
        source_caption_blocks = []
        pending = list(reversed(document["blocks"]))
        while pending:
            node = pending.pop()
            if isinstance(node, list):
                pending.extend(reversed(node))
            elif isinstance(node, dict):
                if node.get("t") == "Div" and dict(node["c"][0][2]).get("custom-style") in ("Figure Caption", "Image Caption"):
                    source_caption_blocks.extend(node["c"][1])
                if "c" in node:
                    pending.append(node["c"])
        source_caption_ids = {id(block) for block in source_caption_blocks}
        citations = {}
        _remove_generated_styles(document, citations, target.parent)
        _normalize_equation_spacing(document)
        _normalize_group_char_underbraces(document)
        # 三线表按 Word 中的实际文字和合并关系回转, 排版选项从表格说明中恢复.
        source_tables = []
        source_notes = []
        booktabs_math = {}
        pending = list(reversed(document["blocks"]))
        while pending:
            node = pending.pop()
            if isinstance(node, list):
                pending.extend(reversed(node))
            elif isinstance(node, dict):
                if node.get("t") == "Table":
                    source_tables.append(node)
                elif node.get("t") == "Div" and "table-note" in node["c"][0][1]:
                    source_notes.append(node)
                if "c" in node:
                    pending.append(node["c"])
        math_sources = []
        for table, block in zip(source_word.tables, source_tables):
            description = table._tbl.tblPr.find(qn("w:tblDescription"))
            marker = description.get(qn("w:val"), "") if description is not None else ""
            if marker.startswith(BOOKTABS_DESCRIPTION_PREFIX):
                math_sources.append(([block["c"][3], block["c"][4], block["c"][5]], table._tbl))
        notes = [paragraph for paragraph in source_word.paragraphs if paragraph.style.name == TABLE_NOTE_STYLE]
        math_sources.extend((block["c"][1], note._p) for block, note in zip(source_notes, notes))
        caption_paragraphs = [paragraph for paragraph in source_word.paragraphs
                              if paragraph.style.name in ("Figure Caption", "Image Caption")
                              and (paragraph.text.strip() or next(paragraph._p.iter(qn("m:oMath")), None) is not None)]
        math_sources.extend(([block], paragraph._p) for block, paragraph in zip(source_caption_blocks, caption_paragraphs))
        # Pandoc 回读会丢失数学正体; 依据 Word 的实际 m:sty="p" 恢复正体字母, 如 PRAUC.
        for blocks, element in math_sources:
            math_nodes = []
            pending = [blocks]
            while pending:
                node = pending.pop()
                if isinstance(node, list):
                    pending.extend(reversed(node))
                elif isinstance(node, dict):
                    if node.get("t") == "Math":
                        math_nodes.append(node)
                    elif "c" in node:
                        pending.append(node["c"])
            for node, formula in zip(math_nodes, element.iter(qn("m:oMath"))):
                letter_fragments = []
                fragment = ""
                fragment_normal = False
                previous_parent = None
                for run in formula.iter(qn("m:r")):
                    style = run.find("./" + qn("m:rPr") + "/" + qn("m:sty"))
                    text = "".join(item.text or "" for item in run.iter(qn("m:t")))
                    letters = re.fullmatch(r"[A-Za-z]+", text)
                    normal = style is not None and style.get(qn("m:val")) == "p"
                    if fragment and (not letters or normal != fragment_normal or run.getparent() is not previous_parent):
                        letter_fragments.append((fragment, fragment_normal))
                        fragment = ""
                    if letters:
                        fragment += text
                        fragment_normal = normal
                        previous_parent = run.getparent()
                if fragment:
                    letter_fragments.append((fragment, fragment_normal))
                expression = node["c"][1]
                matches = [match for match in re.finditer(r"\\[A-Za-z]+|[A-Za-z]+", expression) if not match.group(0).startswith("\\")]
                if [match.group(0) for match in matches] == [fragment for fragment, _ in letter_fragments]:
                    for match, (_, normal) in reversed(list(zip(matches, letter_fragments))):
                        if normal and not expression[:match.start()].endswith((r"\mathrm{", r"\text{", r"\operatorname{")):
                            expression = expression[:match.start()] + r"\mathrm{" + match.group(0) + "}" + expression[match.end():]
                    node["c"][1] = expression
        for table, block in zip(source_word.tables, source_tables):
            description = table._tbl.tblPr.find(qn("w:tblDescription"))
            marker = description.get(qn("w:val"), "") if description is not None else ""
            if not marker.startswith(BOOKTABS_DESCRIPTION_PREFIX):
                continue
            layout = json.loads(marker[len(BOOKTABS_DESCRIPTION_PREFIX):])
            block["c"][0][2].append(["layout", "booktabs"])
            for option in ("outline", "col-rules", "pagination", "page-break"):
                if option in layout:
                    block["c"][0][2].append([option, layout[option]])
            proportions = layout["widths"]
            if not sum(proportions):
                actual_widths = [column.width for column in table.columns]
                proportions = [width / sum(actual_widths) for width in actual_widths]
            for column, proportion in zip(block["c"][2], proportions):
                if proportion:
                    column[1] = {"t": "ColWidth", "c": proportion}
            rows = list(block["c"][3][1])
            for body in block["c"][4]:
                rows.extend(body[2] + body[3])
            rows.extend(block["c"][5][1])
            # Word 插删数据行后, 通栏合并的组标题仍跟随实际表行, 不沿用旧行号.
            groups = [index for index, row in enumerate(table.rows)
                      if layout["groups"] and index >= layout["headers"] and len(row._tr.tc_lst) == 1
                      and row._tr.tc_lst[0].grid_span == len(table.columns)]
            for index in groups:
                if index < len(rows):
                    rows[index][0][1].append("table-group")
            for index in layout.get("dividers", []):
                if index < len(rows):
                    rows[index][0][1].append("table-divider")
            # 合并表格会输出为 HTML; 临时替换数学节点, 避免 Pandoc 把公式降为斜体字母和 HTML 下标.
            pending = [block["c"]]
            while pending:
                node = pending.pop()
                if isinstance(node, list):
                    pending.extend(reversed(node))
                elif isinstance(node, dict):
                    if node.get("t") == "Math":
                        token = f"MDBOOKTABSMATH{len(booktabs_math) + 1:06d}"
                        booktabs_math[token] = "$" + node["c"][1] + "$"
                        node.clear()
                        node.update({"t": "Str", "c": token})
                    elif "c" in node:
                        pending.append(node["c"])
        for anchor in source_word.element.body.iter(qn("wp:anchor")):
            properties = anchor.find(qn("wp:docPr"))
            title = properties.get("title", "") if properties is not None else ""
            if title.startswith((PPT_TITLE_PREFIX, PPT_EDITED_TITLE_PREFIX)):
                raise ValueError("PPT 图集图片已改为 Word 浮动对象，无法可靠回转；请改为与文字在一行后重试")
        marked_images = {}
        edited_images = {}
        relations_by_title = {}
        source_paragraphs = {id(paragraph._p): paragraph for paragraph in source_word.paragraphs}
        for shape in source_word.inline_shapes:
            inline = shape._inline
            title = inline.docPr.get("title", "")
            if title.startswith(PPT_TITLE_PREFIX):
                prefix = PPT_TITLE_PREFIX
            elif title.startswith(PPT_EDITED_TITLE_PREFIX):
                prefix = PPT_EDITED_TITLE_PREFIX
            else:
                continue
            encoded = title[len(prefix):]
            try:
                metadata = json.loads(zlib.decompress(base64.urlsafe_b64decode(encoded + "=" * (-len(encoded) % 4))))
                relation = inline.xpath(".//a:blip")[0].get(qn("r:embed"))
                relations_by_title.setdefault(title, []).append(relation)
            except (ValueError, IndexError, KeyError, zlib.error) as exc:
                raise ValueError("Word 中的 PPT 图名标记已损坏") from exc
            if prefix == PPT_TITLE_PREFIX:
                paragraph_element = inline.getparent()
                while paragraph_element is not None and paragraph_element.tag != qn("w:p"):
                    paragraph_element = paragraph_element.getparent()
                caption_markup = []
                following = paragraph_element.getnext() if paragraph_element is not None else None
                while following is not None and following.tag == qn("w:p"):
                    caption = source_paragraphs.get(id(following))
                    if caption is None or caption.style.name not in ("Figure Caption", "Image Caption"):
                        break
                    caption_markup.append((etree.tostring(caption._p, method="c14n", exclusive=True).decode("utf-8"), caption.style))
                    following = following.getnext()
                marked_images.setdefault(relation, []).append((metadata, picture_markup(inline), source_word.part.related_parts[relation].blob, caption_markup))
            else:
                edited_images.setdefault(relation, []).append(metadata)
        figure_indices = {}
        deck_snapshots = {}
        rendered_figures = {}
        recovered = {}
        blocks = []
        skip_captions = False
        for block_index, block in enumerate(document["blocks"]):
            if skip_captions:
                if id(block) in source_caption_ids:
                    continue
                skip_captions = False
            image_nodes = []
            pending = [block]
            while pending:
                item = pending.pop()
                if isinstance(item, dict):
                    if item.get("t") == "Image":
                        image_nodes.append(item)
                    elif "c" in item:
                        pending.append(item["c"])
                elif isinstance(item, list):
                    pending.extend(reversed(item))
            if len(image_nodes) != 1:
                blocks.append(block)
                continue
            caption_tail = []
            for following in document["blocks"][block_index + 1:]:
                if id(following) not in source_caption_ids:
                    break
                caption_tail.append(following)
            if caption_tail:
                if block.get("t") == "Figure":
                    block["c"][1][1].extend(caption_tail)
                else:
                    block = {"t": "Figure", "c": [["", [], []], [None, caption_tail], [block]]}
                skip_captions = True
            image_node = image_nodes[0]
            # Word 另存后 Pandoc 会以 imageN 命名导出的资源, 关系号仍从图片标题标记取得.
            image_path, image_title = image_node["c"][2]
            title_relations = relations_by_title.get(image_title, [])
            relation = title_relations.pop(0) if title_relations else Path(image_path).stem
            edited_candidates = edited_images.get(relation, [])
            if edited_candidates:
                edited_origin = edited_candidates.pop(0)
                origin_path = Path(edited_origin["path"])
                if origin_path.is_absolute():
                    markdown_origin = origin_path.as_posix()
                else:
                    try:
                        markdown_origin = Path(os.path.relpath(edited_origin["resolved"], target.parent)).as_posix()
                    except ValueError:
                        markdown_origin = Path(edited_origin["resolved"]).as_posix()
                origin_data = {"path": markdown_origin, "name": edited_origin["name"]}
                if "display_width" in edited_origin:
                    origin_data["display_width"] = edited_origin["display_width"]
                origin = json.dumps(origin_data, ensure_ascii=False)
                blocks.append({"t": "RawBlock", "c": ["html", f"<!-- pptfig-edited {origin} -->"]})
                image_node["c"][2][1] = ""
                if block.get("t") == "Figure":
                    image_node["c"][1] = []
                    blocks.append({"t": "Para", "c": [image_node]})
                    blocks.append({"t": "Div", "c": [["", ["ppt-figure-caption"], [["figure-name", edited_origin["name"]]]], block["c"][1][1]]})
                else:
                    blocks.append(block)
                continue
            candidates = marked_images.get(relation, [])
            if not candidates:
                blocks.append(block)
                continue
            metadata, current_markup, word_pixels, caption_markup = candidates.pop(0)
            ppt_path = Path(metadata["resolved"])
            name = metadata["name"]
            baseline = metadata.get("caption_markup")
            same_caption = baseline is not None and len(baseline) == len(caption_markup) and all(
                current == saved or _comparable_caption(current, style, source_word) == _comparable_caption(saved, style, source_word)
                for (current, style), saved in zip(caption_markup, baseline)
            )
            unchanged = current_markup == metadata["markup"] and ppt_path.is_file() and same_caption
            if unchanged:
                try:
                    if ppt_path not in figure_indices:
                        snapshot = media_root / f"deck_{len(deck_snapshots) + 1:06d}.pptx"
                        shutil.copyfile(ppt_path, snapshot)
                        deck_snapshots[ppt_path] = snapshot
                        figure_indices[ppt_path] = read_ppt_figures(snapshot)
                    if name not in figure_indices[ppt_path]:
                        unchanged = False
                    else:
                        key = (ppt_path, name)
                        if key not in rendered_figures:
                            rendered = media_root / f"ppt_compare_{len(rendered_figures) + 1:06d}.png"
                            export_ppt_figures([(deck_snapshots[ppt_path], figure_indices[ppt_path][name][0], rendered)], TEMP_ROOT)
                            rendered_figures[key] = rendered.read_bytes()
                        unchanged = same_image_pixels(word_pixels,rendered_figures[key])
                except (ValueError, RuntimeError, OSError):
                    unchanged = False
            raw_path = metadata["path"]
            if Path(raw_path).is_absolute():
                markdown_path = raw_path.replace("\\", "/")
            else:
                try:
                    markdown_path = Path(os.path.relpath(ppt_path, target.parent)).as_posix()
                except ValueError:
                    markdown_path = ppt_path.as_posix()
            if unchanged:
                token = f"MDPPTRECOVERED{len(recovered) + 1:06d}"
                width_option = "|width=" + metadata["display_width"] if "display_width" in metadata else ""
                recovered[token] = f'{{{{pptfig:"{markdown_path}"|{name}{width_option}}}}}'
                blocks.append({"t": "Para", "c": [{"t": "Str", "c": token}]})
            else:
                image_node["c"][2][1] = ""
                origin_data = {"path": markdown_path, "name": name}
                if "display_width" in metadata:
                    origin_data["display_width"] = metadata["display_width"]
                origin = json.dumps(origin_data, ensure_ascii=False)
                blocks.append({"t": "RawBlock", "c": ["html", f"<!-- pptfig-edited {origin} -->"]})
                if block.get("t") == "Figure":
                    image_node["c"][1] = []
                    blocks.append({"t": "Para", "c": [image_node]})
                    blocks.append({"t": "Div", "c": [["", ["ppt-figure-caption"], [["figure-name", name]]], block["c"][1][1]]})
                else:
                    blocks.append(block)
                print(f"提示：Word 图片、图注或 PPT 来源已有变化，已保留 Word 图及图注并脱离图集引用：{ppt_path} | {name}", file=sys.stderr)
        document["blocks"] = blocks
        images = _export_images(document, media_root, target)
        for block in source_tables:
            if block.get("t") == "Table" and dict(block["c"][0][2]).get("layout") == "booktabs":
                # 即使没有合并单元格也保留 HTML 属性, 避免普通管道表语法丢失三线表选项.
                table_document = {"pandoc-api-version": document["pandoc-api-version"], "meta": {}, "blocks": [block]}
                markup = run_pandoc(pandoc, json.dumps(table_document, ensure_ascii=False), "json", "html", ["--wrap=none"])
                # HTML writer 将 9.5% 列宽截成 9%; 用原始比例恢复小数, 避免往返后十列表被压窄.
                proportions = [column[1].get("c", 0) for column in block["c"][2]]
                if sum(proportions):
                    widths = iter(proportion / sum(proportions) * 100 for proportion in proportions)
                    markup = re.sub(r'(<col\b[^>]*\bstyle="[^"]*?\bwidth:)\s*[^;"%]+%', lambda match: match.group(1) + format(next(widths), ".12g") + "%", markup)
                    markup = re.sub(r'(<table\b[^>]*\bstyle="[^"]*?\bwidth:)\s*[^;"%]+%', r'\g<1>100%', markup)
                block.clear()
                block.update({"t": "RawBlock", "c": ["html", markup]})
        markdown = run_pandoc(
            pandoc, json.dumps(document, ensure_ascii=False), "json", PANDOC_OUTPUT,
            ["--wrap=none"],
        )
        for token in endnote_markers:
            if markdown.count(token) != 1:
                raise ValueError(f"Pandoc 回转后的 EndNote 引文位置不唯一：{token}")
        table_citations = set()
        for match in reversed(list(HTML_TABLE.finditer(markdown))):
            markup = match.group(0)
            if not re.search(r'\bdata-layout=["\']booktabs["\']', markup, re.I):
                markup = re.sub(r"<table\b[^>]*>", "<table>", markup, flags=re.I)
                markup = re.sub(r"<colgroup>.*?</colgroup>\s*", "", markup, flags=re.I | re.S)
            # HTML 读取器把 [@key] 当作文字, 用 span 属性保存引文的 Markdown 写法供重编译.
            for token, literal in endnote_markers.items():
                if token in markup:
                    table_citations.add(token)
                    label = re.search(r"\[@[^\]]+\]", literal).group()
                    markup = markup.replace(token, f'<span data-endnote-markdown="{html.escape(literal)}">{html.escape(label)}</span>')
            if markup != match.group(0):
                markdown = markdown[:match.start()] + markup + markdown[match.end():]
        for token, literal in {**citations, **endnote_markers, **images, **recovered, **booktabs_math}.items():
            if token not in table_citations:
                markdown = markdown.replace(token, literal)
        target.parent.mkdir(parents=True, exist_ok=True)
        target.write_text(_normalize_markdown_spacing(markdown), encoding="utf-8")
