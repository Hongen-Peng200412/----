"""生成 ChimeraX 的原子标记、伪键、预测 FAD 和完整材料核验输入。"""

from io import BytesIO
import hashlib
import json
from pathlib import Path
from xml.etree import ElementTree as ET

import numpy as np
from rdkit import Chem
from scipy.spatial import cKDTree

from visual.geometry import prepare
from visual.receptor import read_pocket


SEED = Path("D:/BACK_UP/古法Chimera/stage3/初始材料_9WUP.cxs")
SEED_SHA = "7817c933cbc79a51c961e93f484e9c814cb61a5c1b36295af3c713adf170ae54"
SEED_ARCHIVE = "/home/penghongen/manuscript_full_history/LigandSeek/runs/sync-20261106T135903Z-d1ad9ddc/project/画图/古法Chimera/stage3/初始材料_9WUP.cxs"


def load_materials(store, work):
    """复用正文三维评价，将局部原子映回完整受体、旧会话编号及沉积原子世界坐标。"""
    if SEED.is_file() and hashlib.sha256(SEED.read_bytes()).hexdigest() == SEED_SHA:
        seed = SEED
    else:
        seed = work / "legacy.cxs"
        seed.write_bytes(store.read_bytes(SEED_ARCHIVE, SEED_SHA))

    scene, metrics = prepare(store, work / "case")
    arrays = np.load(work / "case/assets/9wup_2/arrays.npz", allow_pickle=False)
    # /storage/penghongen/AdaLigand/Ori_Data/parse/9wup/receptor_tokens.npz 始终供应完整受体。
    # 旧 CXS 用 C<chain_index> 和 res_index+1，coords 的行号也是旧 #1 的原子行号。
    raw = "/storage/penghongen/AdaLigand/Ori_Data"
    rec = store.npz(raw + "/parse/9wup/receptor_tokens.npz")
    rc = rec["coords"]
    distances, full_index = cKDTree(rc).query(arrays["receptor_xyz"], k=1)
    if distances.max() > 1e-6 or len(set(full_index)) != len(full_index):
        raise ValueError("局部轴和完整受体坐标未唯一对应")
    # 原 C0 对照仍装在 #5，使用原 sampling/.../C0/9wup/2/poses.sdf 的 sample 18。
    legacy_path = "/storage/penghongen/PocketXMol/sampling/local_cov-C-T0-RA/test/C0/9wup/2/poses.sdf"
    legacy = next(m for m in Chem.ForwardSDMolSupplier(BytesIO(store.read_bytes(legacy_path)), removeHs=False)
                  if m is not None and m.GetIntProp("sample_index") == 18)
    legacy_xyz = Chem.RemoveHs(legacy).GetConformer().GetPositions()

    # 新 h 的 SDF 使用 evaluation/GT 所指 local-c1 原排名首位的原分子和原世界坐标。
    meta = json.loads((work / "case/assets/9wup_2/metadata.json").read_text(encoding="utf8"))
    record = meta["metrics"]["tuned"]
    sampling = record["source"] + "/poses.sdf"
    supplier = Chem.ForwardSDMolSupplier(BytesIO(store.read_bytes(sampling)), removeHs=False)
    h = Chem.RemoveHs(next(m for m in supplier if m is not None and m.GetIntProp("sample_index") == record["sample_index"]))
    if not np.allclose(h.GetConformer().GetPositions(), arrays["tuned"], atol=1e-6, rtol=0):
        raise ValueError("预测位点 h 与正文原子轴不同")
    (work / "h.sdf").write_text(Chem.MolToMolBlock(h, forceV3000=True) + "\n$$$$\n", encoding="ascii")

    groups = {}
    for key, is_backbone in [("side", False), ("main", True)]:
        pairs = [(int(i), int(full_index[j])) for i, j in metrics["build"]["clash_indices"]
                 if bool(rec["is_backbone"][full_index[j]]) == is_backbone]
        indices = sorted({j for _, j in pairs})
        marks = ET.Element("marker_set", name=key + "_clash_atoms")
        for j in indices:
            x, y, z = rc[j]
            ET.SubElement(marks, "marker", id=str(j + 1), x=str(float(x)), y=str(float(y)), z=str(float(z)),
                          r="0.78", g="0.19", b="0.20", radius="0.31")
        ET.ElementTree(marks).write(work / (key + ".cmm"), encoding="utf-8", xml_declaration=True)
        lines = ["; radius = 0.070", "; dashes = 5", "; color = #C4383D"]
        for i, j in pairs:
            name = rec["atom_name"][j].decode().strip()
            lines.append(f'#6@@serial_number={i + 1} #1/C{rec["chain_index"][j]}:{rec["res_index"][j] + 1}@{name}')
        (work / (key + ".pb")).write_text("\n".join(lines) + "\n", encoding="utf8")
        groups[key] = pairs

    # 旧初始会话的 pocket 是四个旧构象合并的 5 Å 整残基选择；额外侧链开关保持该集合。
    all_legacy = np.concatenate([arrays["gt"], arrays["official"], legacy_xyz, arrays["build"]])
    in_pocket = (cKDTree(all_legacy).query(rc)[0] <= 5.0) & (rec["res_type"] < 28)
    chain = rec["chain_index"]
    residue = rec["res_index"] + 1
    pocket = sorted(set(zip(chain[in_pocket].tolist(), residue[in_pocket].tolist())))
    side = sorted({(int(chain[j]), int(residue[j])) for _, j in groups["side"]})
    # 新增 #14 也必须连接卡通。沿原始 C–N 肽键取两层序列邻居，天然截断链间和缺失段。
    other = [p for p in pocket if p not in side]
    scaffold = set(other)
    names = np.char.strip(rec["atom_name"].astype(str))
    left, right = rec["bond_index"]
    peptide = ((names[left] == "C") & (names[right] == "N")) | ((names[left] == "N") & (names[right] == "C"))
    peptide &= (chain[left] == chain[right]) & (residue[left] != residue[right])
    links = list(zip(zip(chain[left[peptide]].tolist(), residue[left[peptide]].tolist()),
                     zip(chain[right[peptide]].tolist(), residue[right[peptide]].tolist())))
    for _ in range(2):
        scaffold |= {b for a,b in links if a in scaffold} | {a for a,b in links if b in scaffold}
    # 复用正文沉积口袋的每个 Cα 及其二级结构类别；token 的残基号与沉积 auth 号不同。
    contact_pairs = [pair for method in ("official", "tuned", "build") for pair in metrics[method]["clash_indices"]]
    segments = read_pocket(store, arrays, contact_pairs)[0]
    ca_rows = np.flatnonzero(names == "CA")
    ca_tree = cKDTree(rc[ca_rows])
    cartoon = []
    for ca, _, kinds in segments:
        distances, nearest = ca_tree.query(ca)
        if distances.max() > 1e-3:
            raise ValueError("正文口袋卡通的 Cα 未能逐个对应完整受体")
        rows = ca_rows[nearest]
        cartoon.append([[int(chain[j]), int(residue[j]), int(kind)] for j, kind in zip(rows, kinds)])
    common = {(c, n) for segment in cartoon for c, n, _ in segment}
    # 校验用全图逐体素摘要与受体及配体世界坐标；正式 CXS 保存完整内嵌地图。
    map_file = store.local_file(raw + "/density/9wup/exp.npy")
    map_meta = store.npz(raw + "/density/9wup/exp.npz")
    values = np.load(map_file, mmap_mode="r", allow_pickle=False).squeeze()
    np.savez(work / "expected.npz", receptor=rc, gt=arrays["gt"], official=arrays["official"],
             legacy=legacy_xyz, build=arrays["build"], tuned=arrays["tuned"])
    evidence = dict(seed=seed.as_posix(), matrix_sha256=hashlib.sha256(values.tobytes()).hexdigest(), pairs=groups,
                    map_step=map_meta["voxel_size"].tolist(),
                    map_origin=(map_meta["origin"] + 0.5*map_meta["voxel_size"]).tolist(),
                    side=side, other=other, other_scaffold=sorted(scaffold-common), cartoon=cartoon,
                    center=scene["center"], rotation=scene["rotation"], contour=scene["contour"],
                    field_width_A=280.0 / scene["pixels_per_A"],
                    metrics=metrics, sources=store.reads)
    (work / "sources.json").write_text(json.dumps(evidence, ensure_ascii=False, indent=2), encoding="utf8")
    return evidence

