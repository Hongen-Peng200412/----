"""在独立 ChimeraX 进程执行一份由 Figure 决定的原生视角命令, 不指定原料、颜色、等值或相机."""

from pathlib import Path
import subprocess


def render_session(work: Path, panel: str):
    """执行 work/commands.json 中名为 panel 的命令列表. initial 构造初始会话, 其余视角总是先从 work/initial.cxs 恢复.

    每次把原生命令拼成一次可粘贴的命令行. 运行脚本、标准输出和错误仅写入本次 work, 成功返回前要求 ChimeraX 自身记录该次命令全部完成.
    """
    program = work / (panel + "-native.py")
    success = work / (panel + "-completed")
    success.unlink(missing_ok=True)
    program.write_text("from pathlib import Path\nimport json, traceback\nfrom chimerax.core.commands import run\n"
        + f"work=Path({work.as_posix()!r})\nkey={panel!r}\n"
        + "steps=json.loads((work/'commands.json').read_text(encoding='utf-8'))[key]\n"
        + "try:\n if key != 'initial': run(session, 'open \"'+(work/'initial.cxs').as_posix()+'\"')\n"
        + " run(session, '; '.join(steps))\n (work/(key+'-completed')).touch()\n"
        + "except BaseException:\n (work/(key+'-error.txt')).write_text(traceback.format_exc(),encoding='utf-8')\n raise\n", encoding="utf-8")
    subprocess.run(["powershell.exe", "-NoProfile", "-ExecutionPolicy", "Bypass", "-File",
        str(Path(__file__).with_name("run_chimerax.ps1")), "-CxcPath", str(program), "-LogPrefix", str(work / panel)], check=True)
    if not success.is_file():
        error = work / (panel + "-error.txt")
        raise RuntimeError(error.read_text(encoding="utf-8") if error.exists() else "ChimeraX 未完成: " + panel)
