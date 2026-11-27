"""从服务器和经过核验的旧初始会话生成正文 Fig. 3g–i 的初始会话、最终视图、教程和重开记录。"""

import argparse
from datetime import datetime
import json
from pathlib import Path
import sys

HERE = Path(__file__).resolve().parent
ROOT = HERE.parents[4]
sys.path[:0] = [str(ROOT), str(HERE), str(HERE.parent)]
from TOOLS.runtime.paths import configure_runtime

configure_runtime(ROOT)
from TOOLS.server_io.source import SourceStore
from TOOLS.chimerax.native_commands import render_session
from materials import load_materials
from views import make_views
from verify import verify
from visual_qa import measure, reference


def build(work):
    """本次 temp 目录装入原件、原生命令、四份内嵌 CXS、逐格 PNG、教程和重开记录。"""
    store = SourceStore(work, Path("D:/AdaLigand_Visualization/server"))
    try:
        evidence = load_materials(store, work)
    finally:
        store.close()
    commands = make_views(work, evidence)
    (work / "commands.json").write_text(json.dumps(commands, ensure_ascii=False, indent=2), encoding="utf8")
    for panel in ("initial", "g", "h", "i"):
        render_session(work, panel)
    verify(work, ROOT)
    # 原生 BACKUP 第一页提供作者采用的同一比例和三角网，三段对比度分别在参考 FAD 两端和中央测量。
    reference(ROOT / "画图/PPT/BACKUP-stage3&3/BACKUP-ghi-v1.pptx", work)
    if not measure(work)["passed_contrast_width_span"]:
        raise ValueError(f"出图参数超出与原生图约定的容差，参见 {work / 'visual-qa.json'}")


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--build", type=Path)
    args = parser.parse_args()
    work = (args.build or ROOT / "temp/figure-build/9WUP-FAD-ghi-ChimeraX" / datetime.now().strftime("%Y%m%dT%H%M%S%f")).resolve()
    work.relative_to(ROOT / "temp")
    if work.exists() and any(work.iterdir()):
        raise FileExistsError(f"需要一个新的空构建目录：{work}")
    work.mkdir(parents=True, exist_ok=True)
    build(work)
