"""在 ChimeraX 中按每页登记的原生命令保存会话与四个图面."""

import json
import sys
from pathlib import Path

from chimerax.core.commands import run


def open_model(session, path, number, name):
    """在指定模型编号打开真实数据, 方便在会话的模型面板中识别."""
    run(session, f'open "{path}" id #{number}')
    run(session, f'rename #{number} "{name}"')


ROOT = Path(__file__).resolve().parents[5]


def collect_views(manifests):
    """将所需 PNG 按具名属主分组. 每个输出路径只出现一次, 各页不可覆盖共用会话的隐藏材料."""
    owners = {}
    for manifest in map(Path, manifests):
        page = json.loads(manifest.read_text(encoding="utf-8"))
        for view in page["views"]:
            owner = (manifest.parent / view.get("source_manifest", manifest.name)).resolve()
            owners.setdefault(owner, set()).add(view["png"])
    return owners


def render_pages(session, manifests):
    """载入各面板固定的材料属主, 导出同名 CXS 和 PNG.

    manifests 是明示的 native.json 文件序列. views 包含相机、可见对象、像素尺寸和输出路径.
    左侧全景与上图显示早版, 右侧显示后版, 下图显示后版与一项实际预测. 隐藏的模型供读者重开检查.
    source_manifest 明确共用图件由哪一页提供科学原件. CXS 引用保存在生产目录中的整幅地图.
    """
    previous = None
    for owner, requested in collect_views(manifests).items():
        spec = json.loads(owner.read_text(encoding="utf-8"))
        inputs, maps = spec["inputs"], spec["maps"]
        # 完整实验图、受体及模拟图相同才保留 1 至 5 号模型. 预测区和姿态按属主重新加载.
        shared = (inputs["old"], inputs["reference"], inputs["receptor"], maps["primary"], maps["simulated"])
        if shared != previous:
            run(session, "close all")
            open_model(session, (ROOT / maps["primary"]).as_posix(), 1, "Complete experimental EMDB map")
            open_model(session, inputs["receptor"], 2, "Actual complete inference receptor")
            open_model(session, (ROOT / maps["simulated"]).as_posix(), 3, "Simulated map of the inference receptor")
            open_model(session, inputs["old"], 4, "Earlier deposited model")
            open_model(session, inputs["reference"], 5, "Later deposited model")
            previous = shared
        else:
            for model in session.models.list():
                if model.id in [(6,), (7,)]:
                    run(session, f"close #{model.id[0]}")
        open_model(session, (ROOT / maps["region"]).as_posix(), 6, f"Find region {spec['blob']}")
        if "pose" in maps:
            open_model(session, (ROOT / maps["pose"]).as_posix(), 7, f"Build original rank {spec['rank']}")
        for view in spec["views"]:
            if view["png"] not in requested:
                continue
            output = ROOT / view["png"]
            output.parent.mkdir(parents=True, exist_ok=True)
            for command in view["commands"]:
                run(session, command)
            session_path = (ROOT / view["cxs"]).as_posix()
            run(session, f'save "{session_path}" includeMaps false')
            run(session, f'save "{output.as_posix()}" width {view["width"]} height {view["height"]} supersample 1')


entry = Path(sys.argv[1]).resolve()
paths = [entry] if entry.name == "native.json" else json.loads(entry.read_text(encoding="utf-8"))
render_pages(session, paths)
