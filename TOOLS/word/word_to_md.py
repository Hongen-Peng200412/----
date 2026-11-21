"""直接运行可把论文草稿.nature.docx 回转成 Markdown."""

from __future__ import annotations

import argparse
import sys
from pathlib import Path

sys.dont_write_bytecode = True
ROOT = Path(__file__).resolve().parents[2]
sys.path.insert(0, str(ROOT))

from TOOLS.word.manuscript_conversion import ENDNOTE_XML, word_to_markdown


def main() -> None:
    parser = argparse.ArgumentParser(description="Nature Article Word → Markdown")
    parser.add_argument("source", nargs="?", type=Path, default=ROOT / "论文草稿.nature.docx")
    parser.add_argument("--output", type=Path, help="输出 Markdown；默认与输入同名，加 .from_word.md")
    parser.add_argument("--endnote-xml", type=Path, default=ENDNOTE_XML, help="EndNote 全库 XML 导出文件")
    options = parser.parse_args()
    stem = options.source.stem.removesuffix(".nature")
    output = options.output or options.source.with_name(stem + ".from_word.md")
    word_to_markdown(options.source, output, endnote_xml=options.endnote_xml)
    print(f"已生成：{output.resolve()}")


if __name__ == "__main__":
    main()
