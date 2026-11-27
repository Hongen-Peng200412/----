"""保存共同原料后的原生视角命令，并从同一命令列表生成三个可粘贴的中文教程。"""

from itertools import groupby
import numpy as np

PANELS = {"g": ("#4", "PocketXMol", "#CD8750"), "h": ("#8", "DG-PocketXMol", "#4878B6"),
          "i": ("#6", "Emap2lig-Build", "#94669C")}
MESH_COLOR = "#969FA6"
EDGE_RADIUS = 0.043


def make_views(work, data):
    """返回初始会话和 g/h/i 的原生命令。相机取正文三维投影的右手基，三格使用同一视野。"""
    def file(name):
        return '"' + (work / name).as_posix() + '"'

    initial = [f'open "{data["seed"]}"', f'open {file("h.sdf")} id #8 name DG_Find_blob4_sample26',
               f'open {file("side.cmm")} id #9', f'open {file("main.cmm")} id #10',
               f'open {file("side.pb")} id #11', f'open {file("main.pb")} id #12',
               "rename #9 Sidechain_clash_atoms_4", "rename #10 Backbone_clash_atoms_6",
               "rename #11 Sidechain_clash_pairs_5", "rename #12 Backbone_clash_pairs_9",
               "rename #5 DG_deposited_site_sample18"]
    def select_residues(mid, residues):
        """把实际链与 token 残基号变成保持链归属的 ChimeraX 原子选择式。"""
        chunks = []
        for ch in sorted({c for c, _ in residues}):
            numbers = sorted({r for c,r in residues if c == ch})
            ranges = []
            for _, items in groupby(enumerate(numbers), key=lambda item: item[1] - item[0]):
                run = [value for _, value in items]
                ranges.append(str(run[0]) if len(run) == 1 else f"{run[0]}-{run[-1]}")
            chunks.append(f"#{mid}/C{ch}:" + ",".join(ranges))
        return "(" + " | ".join(chunks) + ")"

    for mid, name, residues in [(13, "Clash_bearing_sidechains_4", data["side"]),
                                 (14, "Other_pocket_sidechains", data["other"])]:
        selected = select_residues(mid, residues)
        retained = selected if mid == 13 else select_residues(mid, sorted(set(map(tuple, residues + data["other_scaffold"]))))
        initial.extend([f"combine #1 close false retainIds true modelId #{mid} name {name}",
                        f"dssp #{mid}", f"delete #{mid} & ~{retained}", f"hide #{mid} cartoons", f"hide #{mid} atoms",
                        f"show {selected} & sidechain atoms", f"style #{mid} stick",
                        f"size #{mid} stickRadius 0.105", f"color #{mid} #82916F"])
        if mid == 14:
            initial.extend([f'cartoon {select_residues(mid, data["other_scaffold"])} smooth 0',
                            "transparency #14 65 target c"])
    # 使用所有三角边和参考 FAD 限定的表面原位生成可调粗细的折线。整图及等值面仍由 #2 持有。
    mesh_steps = [
        ("show #2 models", "让 ChimeraX 计算地图表面及其三角边。"),
        (f'volume #2 style mesh level {data["contour"]:.11g} step 1 squareMesh false meshLighting false surfaceSmoothing false subdivideSurface false color #BDC4CA',
         "在完整原图上按同一阈值、步长 1 生成三角等值面，保留全部三角边。"),
        ("volume zone #2 nearAtoms #3 range 2 newMap false", "以参考 FAD 的原子为中心，在 2 Å 内保留原等值面。"),
        ("transparency #2 0 target s", "使用实色网线。"),
        ("wait 2", "等原生等值面和近配体区域完成更新。"),
        (f"marker fromMesh #2.1 edgeRadius {EDGE_RADIUS} color {MESH_COLOR} markers #15",
         "沿当前三角边生成同坐标的细棒网，实物线径固定，导出和缩放时保持相对粗细。"),
        ("rename #15 Density_mesh_edges", "将三角网命名为独立的密度显示对象。"),
        ("lighting model #15 directional true shadows false multiShadow false depthCue false",
         "让细棒网在统一的环境光下呈浅灰色，保留真正的三维前后遮挡。"),
        ("transparency #15 18 target ab", "将细棒网设为 82% 不透明度。"),
    ]
    initial.extend(command for command, _ in mesh_steps)
    initial.extend(["size #3 stickRadius 0.18", "hide #2,4-15 models", "show #1,3 models",
                    f'save {file("initial.cxs")} includeMaps true'])

    rotation = np.asarray(data["rotation"])
    cartoon = [(chain, number) for segment in data["cartoon"] for chain, number, _ in segment]
    secondary = []
    for kind, label in enumerate(("环区", "螺旋", "片层")):
        rows = [(c,n) for segment in data["cartoon"] for c,n,k in segment if k == kind]
        if rows:
            secondary.append((f"setattr {select_residues(1, rows)} residues ss_type {kind}",
                              f"将正文口袋中相应残基设为沉积结构标注的{label}。"))
    position = np.asarray(data["center"]) + 85 * rotation[:, 2]
    matrix = ",".join(f"{v:.9g}" for v in np.column_stack((rotation, position)).ravel())
    guide = [
        ("windowsize 1080 540", "把绘图窗口设为和原生 PPT 面板相同的 2∶1。"),
        ("set bgColor white", "使用白色论文背景。"),
        ("lighting soft", "用柔光保留卡通带形和原子棒的明暗。"),
        ("graphics silhouettes false", "使用分子本身的色阶勾勒形状。"),
        ("hide #1 atoms", "先收起完整受体中的原子棒。"),
        ("hide #1 cartoons", "先收起完整受体的卡通，下面只显示口袋局部。"),
        ("dssp #1", "先计算完整受体的二级结构，下面由沉积标注指定论文实际显示的五段。"),
        *secondary,
        (f"cartoon {select_residues(1, cartoon)} smooth 0 suppressBackboneDisplay false",
         "显示与原生面板逐个 Cα 对应的五段肽链，保留真实锚点并允许同时显示主链短棒。"),
        ("color #1 #82916F", "卡通和受体原子统一用灰绿色。"),
        ("transparency #1 65 target c", "仅淡化卡通，近处的共价原子棒保持清楚。"),
        ("show #1/C0:804-805,821@N,CA,C,O atoms", "显出 Tyr847–Tyr848 和 Thr864 的局部主链和羰基。"),
        ("show #1/C0:803@NE atoms", "显示 Arg846 的原始伪键端点。"),
        ("show #1/C0:804,1021@CB atoms", "显示 Tyr847、Trp1064 的原始伪键端点。"),
        ("show #1/C0:881@CG2 atoms", "显示 Thr924 的原始伪键端点。"),
        ("style #1 stick", "用共价键显示参与主链碰撞的肽段。"),
        ("size #1 stickRadius 0.13", "主链棒保持纤细并能接回卡通。"),
        ("size #13,14 stickRadius 0.105", "含碰撞端点的侧链与其余可选侧链共用 0.105 Å 棒半径。"),
        ("transparency (#1/C0:803@NE | #1/C0:804,1021@CB | #1/C0:881@CG2) 100 target a",
         "用 #13 的可切换侧链绘制这四个端点。#1 的原子仍供应伪键。"),
        ("show #1,3,13,15 models", "显示受体、参考 FAD、含碰撞原子的侧链和实验密度的三角细棒网。"),
        ("hide #2 models", "只用一份网显示实验密度；完整地图及其原生线框仍可单独切换。"),
        ("hide #4-12,14 models", "先关闭各预测、原整组和拆分后的碰撞标记及其余口袋侧链。"),
        ("lighting model #15 directional true shadows false multiShadow false depthCue false",
         "消除密度细网自身的阴影和远近褪色，配体与蛋白继续使用立体柔光。"),
        ("transparency #15 18 target ab", "细网保留 82% 不透明度，让前后交错处仍能辨认配体。"),
        ("show #3 atoms", "显示全部 53 个参考 FAD 重原子。"),
        ("style #3 stick", "参考配体采用棒状。"),
        ("size #3 stickRadius 0.18", "将参考 FAD 棒半径设为 0.18 Å，便于沿青色构象辨认其走向。"),
        ("color #3 #279D98", "参考 FAD 用青绿色。"),
        ("camera ortho", "使用正交相机，后方结构和前方结构保持相同尺度。"),
        ("view matrix camera " + matrix, "使用正文所列四个构象共同确定的 PCA 视角与中心。"),
        (f'zoom pixelSize {data["field_width_A"] / 1080:.10g}', "按 PPT 原生投影对应的物理视野设定比例，三个面板共用此值。"),
        ("cofr #3", "将后续交互旋转中心放在参考 FAD。"),
    ]
    commands = {"initial": initial}
    for panel, (mid, method, color) in PANELS.items():
        steps = guide + [(f"show {mid} models", f"打开 {method} 的本例原排名首位。"),
                         (f"show {mid} atoms", "显示该构象全部重原子。"),
                         (f"style {mid} stick", "预测构象使用棒状。"),
                         (f"size {mid} stickRadius 0.24", "调粗预测构象，使其与较细参考构象可区分。"),
                         (f"color {mid} {color}", "沿用正文该方法的颜色。")]
        if panel == "i":
            steps += [("show #9-12 models", "分别打开侧链与主链的红点及对应两组伪键。")]
        steps.append(("wait 3", "等待密度、原子、伪键与透明卡通完成刷新。"))
        lines = [f"# {panel}　{method}", "", "打开同目录的 initial.cxs，将下列整行复制到 ChimeraX 命令栏并回车。", "",
                 chr(96)*3 + "text", "; ".join(cmd for cmd, _ in steps), chr(96)*3, "", "## 逐行讲解", ""]
        lines.extend(f"{n}. {chr(96)}{cmd}{chr(96)}　{why}" for n, (cmd, why) in enumerate(steps, 1))
        lines.extend(["", "Models 面板中，#9/#10 是侧链/主链红点，#11/#12 是对应红虚线。#13 为四条发生侧链碰撞的侧链，#14 为其余旧口袋侧链。#7 保留旧整组 14 对的材料，可单独检查。",
                      "", "## 调整实验密度", "",
                      "关闭 #15 并打开 #2 可查看完整地图的原生等值线框。修改 #2 的阈值或显示范围后，需从新等值面重新生成 #15 才会更新细棒网。下面整行恢复本图采用的阈值和范围；自定阈值时，先替换 level 后的数值。", "",
                      chr(96)*3 + "text", "; ".join(["close #15", *[cmd for cmd,_ in mesh_steps], "hide #2 models", "show #15 models"]), chr(96)*3, ""])
        (work / (panel + "教程.md")).write_text("\n".join(lines), encoding="utf8")
        commands[panel] = [cmd for cmd, _ in steps] + [
            f'save {file(panel + ".cxs")} includeMaps true',
            f'save {file(panel + ".png")} width 1620 height 810 supersample 2']
    return commands

