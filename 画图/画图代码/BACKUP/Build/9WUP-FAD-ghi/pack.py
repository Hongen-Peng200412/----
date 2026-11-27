"""登记单页 BACKUP 的稳定图名与科学来源，保留整页原生图元和双语图注。"""

import json
from pathlib import Path

from TOOLS.figure_runner.catalog import trace_comment
from TOOLS.figure_runner.provenance import update_source_comment
from TOOLS.ppt.deck import Deck, comment_text, set_comment_text


def mark_backup(candidate: Path, folder: Path, root: Path):
    """把已生成的正文单页原生候选登记为本 BACKUP；仅替换稳定名、追溯批注，并注明服务器资料。"""
    spec = json.loads((folder / "figure.json").read_text(encoding="utf8"))
    stable, = spec["figures"]
    deck = Deck(candidate)
    slide, = deck.slides
    refs = [(part, note) for part in slide.comments for note in deck.comments(part)]
    part, marker = next((p, n) for p, n in refs if comment_text(n).startswith("@@"))
    set_comment_text(marker, "@@" + stable)
    deck.changed.add(part)
    key = folder.relative_to(root / "画图/画图代码").as_posix()
    update_source_comment(deck, slide, trace_comment({"folder": key}), True)
    deck.append(slide, "Fig. 3 后备原生整页 → " + spec["pptx"] + " → 画图/画图代码/" + key +
                "/trace.md。原件根为 /storage/penghongen/Matcher、/storage/penghongen/PocketXMol、"
                "/storage/penghongen/Adaligand_E2E/test/test_0、/storage/penghongen/Emap2lig/contour_level_20261026 "
                "及 /storage/penghongen/AdaLigand/Ori_Data。")
    deck.save(candidate.parent, candidate.parent / "source-comment-before-backup")

