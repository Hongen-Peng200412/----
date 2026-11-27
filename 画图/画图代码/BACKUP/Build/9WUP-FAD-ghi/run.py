"""从图 3 服务器原件重建 a–f 统计及 g–i 原生分子视图，生成单页后备 PPT。"""

import argparse
from datetime import datetime, timezone
import json
import os
from pathlib import Path
import sys

HERE = Path(__file__).resolve().parent
ROOT = HERE.parents[4]
MAIN = ROOT / "画图/画图代码/正文/Fig5-result-Match&Build"
sys.path[:0] = [str(ROOT), str(MAIN)]
from TOOLS.runtime.paths import configure_runtime, load_module

configure_runtime(ROOT)
from TOOLS.ppt.captions import preserve_notes
from pack import mark_backup


def build(work):
    """复用正文负责的服务器取料、a–f 统计及可编辑 9WUP 绘图，沿用作者图注并加上本页追溯。"""
    staged = load_module(MAIN / "build.py", "fig3_native_page").build_native(work)
    main_spec = json.loads((MAIN / "figure.json").read_text(encoding="utf8"))
    preserve_notes(staged, ROOT / main_spec["pptx"], main_spec["figures"])
    mark_backup(staged, HERE, ROOT)
    return staged


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--build", type=Path)
    args = parser.parse_args()
    work = (args.build or ROOT / "temp/figure-build/9WUP-FAD-ghi" / datetime.now(timezone.utc).strftime("%Y%m%dT%H%M%S%fZ")).resolve()
    work.relative_to(ROOT / "temp")
    if work.exists() and any(work.iterdir()):
        raise FileExistsError(f"需要空的构建目录：{work}")
    os.environ["MPLCONFIGDIR"] = str(work / "matplotlib")
    print(build(work))

