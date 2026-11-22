"""在 ChimeraX 中按冻结输入写入各位点的原生会话与图像."""

from pathlib import Path
import json
import numpy as np
from chimerax.geometry import Place
from functools import partial
from chimerax.core.commands import run
from chimerax.atomic import AtomicStructure


def render(session, case_file):
    """打开完整受体、该位点实验密度与实际预测, 按科学页的固定取景导出."""
    item = json.loads(Path(case_file).read_bytes())
    output = Path(item["out"])
    materials = Path(item["d"])
    scene_path = output / "view.cxs"
    image_path = output / "view.png"
    cmd = partial(run, session, log=False)
    # #1 保留完整受体供重开时浏览, 正式面板用 #2 显示同坐标系的口袋局部.
    if item["receptor_path"]:
        cmd(f'open "{item["receptor_path"]}" id #1')
        cmd('rename #1 "Complete receptor (hidden)"')
        cmd("hide #1 models")
    cmd("set bgColor white")
    cmd("windowsize 800 570")
    cmd("camera ortho")
    cmd("lighting soft")
    cmd("graphics silhouettes false")
    if (materials / "pocket.pdb").exists():
        cmd(f'open "{(materials/"pocket.pdb").as_posix()}" id #2')
        cmd('rename #2 "Pocket residues, original coordinates"')
        cmd("hide #2 atoms")
        cmd("cartoon #2")
        cmd("color #2 #abb8c2 target c")
    cmd(f'open "{(materials/"density.mrc").as_posix()}" id #3')
    cmd('rename #3 "Experimental density, local native grid"')
    level = item["contour"]
    if level is None:
        raise ValueError("Contour missing for " + item["case"])
    cmd(f"volume #3 style mesh level {level} color #8b9ca8 meshLighting false")
    if (materials / "find.mrc").exists():
        cmd(f'open "{(materials/"find.mrc").as_posix()}" id #4')
        cmd('rename #4 "LigandSeek Find region ' + str(item["blob"]) + '"')
        cmd("volume #4 step 1 style surface level 0.5 color #2aa27a")
        cmd("transparency #4 74 target s")
        cmd("show #4 models")
    if (materials / "reference.pdb").exists():
        cmd(f'open "{(materials/"reference.pdb").as_posix()}" id #5')
        cmd('rename #5 "Comparison coordinate model"')
        cmd("show #5 atoms")
        cmd("style #5 stick")
        cmd("color #5 #256dae")
        cmd("volume zone #3 nearAtoms #5 range 4")
    if (materials / "markers.pdb").exists():
        cmd(f'open "{(materials/"markers.pdb").as_posix()}" id #7')
        cmd('rename #7 "Deposited key residues"')
        cmd("hide #7 cartoons")
        cmd("show #7 atoms")
        cmd("style #7 stick")
        cmd("color #7 #dc934a")
        if not (materials / "reference.pdb").exists():
            cmd("volume zone #3 nearAtoms #7 range 6")
    # #5 为冻结参照, #6 为实际模型姿态, 两份坐标均已在原实验图中定位.
    if (materials / "prediction.sdf").exists():
        cmd(f'open "{(materials/"prediction.sdf").as_posix()}" id #6')
        cmd('rename #6 "LigandSeek actual ranked pose"')
        cmd("show #6 atoms")
        cmd("style #6 stick")
        cmd("color #6 #df882f")
    focus = (
        "#5"
        if (materials / "reference.pdb").exists()
        else ("#4" if (materials / "find.mrc").exists() else "#2")
    )
    cmd("hide pseudobonds")
    if (materials / "markers.pdb").exists():
        cmd("view #7" + (",5" if (materials / "reference.pdb").exists() else ",4"))
        cmd("zoom 0.67")
    else:
        cmd("view " + focus)
        cmd("zoom 0.66")

    # 优先以结构标记的侧链、其次以配体参照选择邻近环境.原子坐标以 Å 计.
    target = session.models.list(
        type=AtomicStructure, model_id=(7,)
    ) or session.models.list(type=AtomicStructure, model_id=(5,))
    if target:
        xyz = target[0].atoms.coords
        if (materials / "pocket.pdb").exists():
            pocket = session.models.list(type=AtomicStructure, model_id=(2,))[0]
            # [口袋原子数, 参照原子数], 只展示距标记 4.5 Å 内原子的所属残基.
            distances = np.linalg.norm(
                pocket.atoms.coords[:, None, :] - xyz[None, :, :], axis=2
            )
            nearby = pocket.atoms[distances.min(axis=1) < 4.5].unique_residues.atoms
            nearby.displays = True
            cmd("size #2 stickRadius 0.09")
            cmd("color #2 #abb5bd target a")
        if (materials / "markers.pdb").exists():
            cmd("size #7 stickRadius 0.18")
            if item["case"] == "5wj9":
                cmd("label #7:179,220,230 residues height 1.05 color #694821")
        cmd("turn y 25")
        cmd("turn x -16")
        if (materials / "markers.pdb").exists():
            cmd("view #7" + (",5" if (materials / "reference.pdb").exists() else ",4"))
            cmd("zoom 0.46")
        else:
            cmd("view " + focus)
            cmd("zoom 0.61")
    # 保存于具名科学页的原生相机坐标和正投影视宽, 单位为 Å.
    camera = session.main_view.camera
    camera.position = Place(matrix=item["camera"]["place"])
    camera.field_width = item["camera"]["field_width"]
    cmd("wait 2")
    cmd(f'save "{image_path.as_posix()}" width 960 height 680 supersample 2')
    cmd(f'save "{scene_path.as_posix()}" includeMaps true')
