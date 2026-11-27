"""从 9WUP 沉积结构构造受体的局部卡通、碰撞侧链和主链短棒。"""

from collections import defaultdict
from io import StringIO

import numpy as np
from Bio.PDB.MMCIF2Dict import MMCIF2Dict
from PIL import Image, ImageDraw
from scipy.interpolate import CubicSpline
from scipy.spatial import cKDTree
from skimage.measure import approximate_polygon, find_contours

from TOOLS.ppt.native_geometry import bonds_layer, project


def read_pocket(store, arrays, pairs):
    """返回共享的三维卡通片段、真实受体键和 auth 残基编号。pairs 为配体轴及局部受体轴的下标对。"""
    # 原件 /storage/penghongen/AdaLigand/Ori_Data/raw/rcsb_mmcif/9wup.cif 的 atom_site 含沉积世界 XYZ/Å 与 auth 编号，struct_conf、struct_sheet_range 标注螺旋及片层。
    # 受体 token 与密度的生产说明见 C:/Users/15919/Desktop/AdaLigand/Data_Preprocessing/Ori_Data/README.md。按世界坐标接回 token 时同时核对原子名，例如 A 链 Tyr847 的 CB。
    remote = "/storage/penghongen/AdaLigand/Ori_Data/raw/rcsb_mmcif/9wup.cif"
    cif = MMCIF2Dict(StringIO(store.read_bytes(remote).decode("utf-8")))
    sites = {k.removeprefix("_atom_site."): v for k, v in cif.items() if k.startswith("_atom_site.")}
    xyz = np.asarray([sites["Cartn_" + axis] for axis in "xyz"], dtype=float).T
    atom_names = np.asarray(sites["auth_atom_id"])
    ids = np.unique(np.asarray(pairs, dtype=int)[:, 1])
    distance, raw_ids = cKDTree(xyz).query(arrays["receptor_xyz"][ids])
    if np.any(distance > 1e-3) or not np.array_equal(atom_names[raw_ids], arrays["receptor_atom_name"][ids].astype(str)):
        raise ValueError("碰撞受体 token 与沉积 mmCIF 的原子位置或名称不一致")
    if {sites["auth_asym_id"][i] for i in raw_ids} != {"A"}:
        raise ValueError("当前 9WUP 口袋的碰撞端点须属于沉积 A 链")
    by_backbone = arrays["receptor_is_backbone"][ids].astype(bool)
    hit_residues = np.array([int(sites["auth_seq_id"][i]) for i in raw_ids])
    sidechain, backbone = set(hit_residues[~by_backbone]), set(hit_residues[by_backbone])

    # 本例蛋白 A 链按沉积 auth 序号排列。只接有完整坐标且相邻 C–N 距离支持肽键的残基，不跨越链断点。
    residues = defaultdict(dict)
    residue_types = {}
    for i, group in enumerate(sites["group_PDB"]):
        if group == "ATOM" and sites["auth_asym_id"][i] == "A" and sites["label_alt_id"][i] in (".", "A") and sites["pdbx_PDB_model_num"][i] == "1":
            resid = int(sites["auth_seq_id"][i])
            residues[resid][atom_names[i]] = i
            residue_types[resid] = sites["auth_comp_id"][i]
    residue_numbers = np.array(sorted(r for r, atoms in residues.items() if {"N", "CA", "C", "O"} <= atoms.keys()))
    ca = np.array([xyz[residues[r]["CA"]] for r in residue_numbers])
    carbonyl = np.array([xyz[residues[r]["O"]] - xyz[residues[r]["C"]] for r in residue_numbers])
    peptide = np.array([np.linalg.norm(xyz[residues[a]["C"]] - xyz[residues[b]["N"]]) < 1.9 for a, b in zip(residue_numbers, residue_numbers[1:])])
    secondary = np.zeros(len(ca), dtype=int)
    for category, kind in [("_struct_conf", 1), ("_struct_sheet_range", 2)]:
        for i, chain in enumerate(cif[category + ".beg_auth_asym_id"]):
            if chain == "A" and (kind == 2 or cif["_struct_conf.conf_type_id"][i].startswith("HELX")):
                first = int(cif[category + ".beg_auth_seq_id"][i])
                last = int(cif[category + ".end_auth_seq_id"][i])
                secondary[(residue_numbers >= first) & (residue_numbers <= last)] = kind
    # 参考 FAD 周围的 Cα 与本图全部碰撞残基决定卡通取材。每个入选位置向两侧各延伸两个相连残基，给螺旋、箭头和环区留出上下文。
    near = cKDTree(arrays["gt"]).query(ca)[0] < 6.0
    hit = np.isin(residue_numbers, list(sidechain | backbone))
    selected = near | hit
    for _ in range(2):
        selected |= np.r_[False, selected[:-1] & peptide] | np.r_[selected[1:] & peptide, False]
    members = np.flatnonzero(selected)
    runs = np.split(members, np.flatnonzero((np.diff(members) != 1) | ~peptide[members[:-1]]) + 1)
    # 仅一枚 Cα 掠过口袋边缘的短段容易投影成孤立碎片。涉及碰撞的肽段始终保留，其余链段需至少两个近邻 Cα。
    segments = [(ca[run], carbonyl[run], secondary[run]) for run in runs if len(run) >= 3 and (hit[run].any() or near[run].sum() >= 2)]

    # 完整侧链从真实 Cα 经 CB 伸出。主链端点所在残基同时显示 N/CA/C/O；相邻 Tyr847–Tyr848 另显示其真实肽键。
    chemistry = defaultdict(list)
    for residue_type, left, right in zip(cif["_chem_comp_bond.comp_id"], cif["_chem_comp_bond.atom_id_1"], cif["_chem_comp_bond.atom_id_2"]):
        chemistry[residue_type].append((left, right))
    bonds = []
    for r in sorted(sidechain | backbone):
        atoms = residues[r]
        shown = set()
        if r in sidechain:
            shown.update(atoms.keys() - {"N", "C", "O", "OXT"})
        if r in backbone:
            shown.update(atoms.keys() & {"N", "CA", "C", "O", "OXT"})
        bonds.extend((atoms[a], atoms[b]) for a, b in chemistry[residue_types[r]] if a in shown and b in shown)
        if r in backbone and r + 1 in backbone and np.linalg.norm(xyz[atoms["C"]] - xyz[residues[r + 1]["N"]]) < 1.9:
            bonds.append((atoms["C"], residues[r + 1]["N"]))
    atom_ids, edges = np.unique(np.asarray(bonds), return_inverse=True)
    if not set(raw_ids) <= set(atom_ids):
        raise ValueError("受体碰撞端点应全部落在可见的真实受体键上")
    labels = {key: [f"A:{residue_types[r]}{r}" for r in sorted(values)] for key, values in [("sidechain", sidechain), ("backbone", backbone)]}
    return segments, xyz[atom_ids], edges.reshape(-1, 2), labels


def project_pocket(pocket, center, rotation, scale, offset, color):
    """将 Cα 样条带面投影为按表面亮度分层的可编辑轮廓，并按同一相机投影受体键。"""
    segments, atom_xyz, bonds, _ = pocket
    faces = []
    for ca, carbonyl, kinds in segments:
        # 三次样条在整数处穿过真实 Cα。螺旋的带宽沿局部螺旋轴，片层沿肽面横向展开；环区为细管。
        positions = np.arange(len(ca))
        t = np.linspace(0, len(ca) - 1, 8 * (len(ca) - 1) + 1)
        spline = CubicSpline(positions, ca, axis=0, bc_type="natural")
        midline = spline(t)
        tangent = spline(t, 1)
        tangent /= np.linalg.norm(tangent, axis=1)[:, None]
        across = carbonyl.copy()
        for i in np.flatnonzero(kinds == 1):
            across[i] = ca[min(i + 2, len(ca) - 1)] - ca[max(i - 2, 0)]
        for i in range(1, len(across)):
            if across[i] @ across[i - 1] < 0:
                across[i] *= -1
        across = CubicSpline(positions, across, axis=0, bc_type="natural")(t)
        across -= tangent * np.sum(tangent * across, axis=1)[:, None]
        across /= np.maximum(np.linalg.norm(across, axis=1), 1e-8)[:, None]
        normal = np.cross(tangent, across)
        halfwidth = np.choose(kinds, [0.30, 0.98, 1.05])
        # β 链 C 端以箭头收束，标出主链方向；只有片层确实延续到该残基才生成箭头。
        for i in np.flatnonzero((kinds[:-1] == 2) & (kinds[1:] != 2)):
            if i > 0 and kinds[i - 1] == 2:
                halfwidth[i - 1], halfwidth[i] = 1.55, 0.25
        width = np.interp(t, positions, halfwidth)
        thick = np.interp(t, positions, np.choose(kinds, [0.30, 0.16, 0.13]))
        phi = np.arange(8) * (2 * np.pi / 8)
        tube = midline[:, None, :] + (width[:, None] * np.cos(phi))[:, :, None] * across[:, None, :] + (thick[:, None] * np.sin(phi))[:, :, None] * normal[:, None, :]
        front = project(tube.reshape(-1, 3), center, rotation, scale, offset).reshape(tube.shape)
        # 按视深排序四边形，以观察方向左上方的平行光计算同一灰绿色下的 6 级明暗。
        world = tube @ rotation
        screen = np.stack([front[:-1], front[1:], np.roll(front[1:], -1, axis=1), np.roll(front[:-1], -1, axis=1)], axis=2)
        normals = np.cross(world[1:] - world[:-1], np.roll(world[:-1], -1, axis=1) - world[:-1])
        normals /= np.maximum(np.linalg.norm(normals, axis=2), 1e-9)[:, :, None]
        normals *= np.where(normals[:, :, 2:3] < 0, -1, 1)
        lighting = np.clip(normals @ np.array([-.45, .52, .72]), 0, 1)
        for quad, light in zip(screen.reshape(-1, 4, 3), lighting.ravel()):
            faces.append((quad[:, 2].mean(), quad[:, :2], 1 + int(np.rint(5 * (1 - light)))))

    # 仅用放大四倍的遮挡平面求可见带面轮廓。等值边界以 0.2 显示像素精度回写 PowerPoint 自由曲线；坐标、指标和碰撞关系均来自上游三维数组。
    magnify = 4
    canvas = Image.new("L", (280 * magnify, 140 * magnify))
    draw = ImageDraw.Draw(canvas)
    for _, quad, shade in sorted(faces, key=lambda f: f[0]):
        draw.polygon([tuple(xy * magnify) for xy in quad], fill=shade)
    mask = np.pad(np.asarray(canvas), 1)
    layers = []
    for shade in range(1, 7):
        contours = find_contours((mask >= shade).astype(np.uint8), 0.5)
        polygons = []
        for contour in contours:
            path = approximate_polygon(contour, tolerance=.8)
            if len(path) >= 4:
                points = np.clip((path[:, ::-1] - .5) / magnify, [0, 0], [280, 140])
                polygons.append(points.tolist())
        if polygons:
            # 每级用同一受体色与白纸调和，保留纸面层次；完整色块覆盖上一层，无重叠透明面的暗边。
            opacity = .26 + .065 * (shade - 1)
            rgb = [round(int(color[k:k + 2], 16) * opacity + 255 * (1 - opacity)) for k in (1, 3, 5)]
            layers.append(dict(kind="ribbon", name=f"Cartoon_{shade}", parts=polygons, color="#" + "".join(f"{c:02x}" for c in rgb)))
    sticks = project(atom_xyz, center, rotation, scale, offset)
    layers.append(bonds_layer(sticks, bonds, color, 1.55, .95, "Receptor"))
    return layers

