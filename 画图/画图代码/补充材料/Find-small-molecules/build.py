"""重建 94 个 PDB 的小分子检测结果, 共享正文 Fig3 的科学定义与统计面板布局."""
from pathlib import Path
from TOOLS.runtime.paths import load_module


def build(output: Path):
    """从原件生成小分子三个面板, 本目录的 figure.json 和 display.json 决定图名与排版."""
    here = Path(__file__).resolve().parent
    main = here.parents[1] / "正文/Fig3-result-Find/build.py"
    return load_module(main, "find_statistics").build_statistics(output, "small", here)
