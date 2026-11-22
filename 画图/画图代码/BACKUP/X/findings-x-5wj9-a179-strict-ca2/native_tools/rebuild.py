"""用冻结的结构、地图和模型输出重新生成指定 X 科学页的 ChimeraX 会话与图片."""

import argparse
import gzip
import json
from pathlib import Path
import shutil
import subprocess
import tempfile

import mrcfile
from scene_materials import MIRROR, local, prepare


def archived_commands(page, config, output, scratch):
    """解析历史原生视图中已归档的路径, 将整套命令写入本次渲染目录."""
    xroot = page.parent
    # 原版命令展开为每个独立对象的 open、样式、相机、PNG 与 CXS 保存.
    paths = {
        "{mirror}": MIRROR.as_posix(),
        "{xroot}": xroot.as_posix(),
        "{session}": (output / "view.cxs").as_posix(),
        "{png}": (output / "view.png").as_posix(),
    }
    if "fullmap" in config["inputs"]:
        fullmap = scratch / "experimental.mrc"
        with gzip.open(local(config["inputs"]["fullmap"]), "rb") as source:
            with fullmap.open("wb") as dest:
                shutil.copyfileobj(source, dest)
        paths["{fullmap}"] = fullmap.as_posix()
    commands = []
    for original in config["commands"]:
        command = original
        for marker, filename in paths.items():
            command = command.replace(marker, filename)
        commands.append(command)
    return commands


def main():
    """读取单页的生产声明, 由既有 ChimeraX 启动器重放全部科学显示步骤."""
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("page", type=Path, help="含 page.json 的具名科学页目录")
    parser.add_argument("output", type=Path, help="输出 view.png 和 view.cxs 的目录")
    args = parser.parse_args()
    page = args.page.resolve()
    output = args.output.resolve()
    output.mkdir(parents=True, exist_ok=True)
    paper = next(
        parent
        for parent in page.parents
        if (parent / "TOOLS/chimerax/run_chimerax.ps1").is_file()
    )
    with tempfile.TemporaryDirectory(prefix="findings-x-native-") as tmp:
        scratch = Path(tmp)
        program = scratch / "rebuild.py"
        science = page / "scene.json"
        if science.is_file():
            declaration = json.loads(science.read_bytes())
            with mrcfile.open(local(declaration["map"]), permissive=True) as density:
                scene = prepare(science, density, scratch / "materials", output)
            filename = scratch / "native.json"
            filename.write_text(json.dumps(scene, ensure_ascii=False), encoding="utf-8")
            source = Path(__file__).with_name("draw_native.py").resolve()
            code = f"exec(compile(open({str(source)!r},encoding='utf-8').read(),{str(source)!r},'exec'))\nrender(session,{str(filename)!r})\n"
        else:
            frozen = json.loads((page / "archived-scene.json").read_bytes())
            commands = archived_commands(page, frozen, output, scratch)
            code = "from chimerax.core.commands import run\n"
            code += (
                "\n".join(f"run(session,{command!r},log=False)" for command in commands)
                + "\n"
            )
        receipt = scratch / "completed"
        code += f"from pathlib import Path\nPath({str(receipt)!r}).touch()\n"
        program.write_text(code, encoding="utf-8")
        subprocess.run(
            [
                "powershell",
                "-NoProfile",
                "-ExecutionPolicy",
                "Bypass",
                "-File",
                str(paper / "TOOLS/chimerax/run_chimerax.ps1"),
                "-CxcPath",
                str(program),
                "-LogPrefix",
                str(scratch / "native"),
            ],
            check=True,
        )
        if not receipt.is_file():
            raise RuntimeError("ChimeraX 未执行完该页命令.")
        for name in ("view.cxs", "view.png"):
            if not (output / name).is_file():
                raise FileNotFoundError(output / name)


if __name__ == "__main__":
    main()
