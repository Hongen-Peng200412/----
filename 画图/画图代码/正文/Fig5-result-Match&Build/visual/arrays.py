"""从原服务器结构、原排名与密度生成9WUP当前病例的绘图数组.

prepare(store, output) 从服务器读取三种方法的原排名首位及其输入条件，在本次 temp 中生成 arrays.npz 和 metadata.json。
"""

from io import BytesIO, StringIO
import json
from pathlib import Path

import numpy as np

from rdkit import Chem
from Bio.PDB.MMCIF2Dict import MMCIF2Dict


def prepare(store, output: Path):
    """恢复当前9WUP/FAD(A:1103)的53重原子及共享局部受体/密度.

    返回arrays和metadata, 同时写output/arrays.npz、metadata.json, 全部只供本次构建.
        - arrays.gt/official/tuned/build: 各为(53,3)世界XYZ/Å, 依次为真实、官方、DG、Emap2lig坐标.
        - arrays.element: (53,)原子序数, 与四份配体坐标同轴.
        - arrays.bonds: (B,3), 两端为该配体原子轴下标, 第三列为键阶.
        - arrays.receptor_xyz: (R_local,3)世界XYZ/Å, 保存原邻近受体原子.
        - arrays.receptor_element/receptor_res_index/receptor_atom_name: 各为(R_local,)原属性, 与局部受体坐标同轴.
        - arrays.receptor_bonds: (B_local,2)局部受体原子下标, 已从完整受体轴重映射.
        - arrays.density: (Z_local,Y_local,X_local)原体素值, 裁切后不重新采样.
        - arrays.origin/voxel_size: (3,)XYZ/Å, 为裁后网格边界与步长, 体素中心需加0.5个voxel.
        - arrays.contour: float, 原密度等值面标量.
        - metadata.pdb_id/occurrence_id/occurrence: 原PDB、真实实例编号及完整原实例记录.
        - metadata.metrics: official/tuned 各保存原 sample_index、RMSD 和姿态来源目录。
          tuned 另存预测 blob 编号、local-c1 协议及实际给定的中心 XYZ（Å）。
        - metadata.build: dict, Emap原Top1记录, 不按真实RMSD重选.
        - metadata.sources: list[dict], 本次实际原件地址、摘要与大小.
        - metadata.density_slice_xyz: [low,high], 两个(3,)XYZ网格下标, 低端含、高端不含.
    """
    pdb, occurrence = "9wup", 2
    raw = "/storage/penghongen/AdaLigand/Ori_Data"
    pocket = "/storage/penghongen/PocketXMol"
    emap = "/storage/penghongen/Emap2lig/contour_level_20261026"
    # /storage/penghongen/PocketXMol/data/smiles-v1/frozen/test.jsonl: 一行一个冻结实例, prepared_smiles定义重原子/键顺序; 本图只取pdb_id=9wup,candidate_id=2. 生产说明: C:/Users/15919/Desktop/PocketXMol/docking/README.md; /home/penghongen/Feedback/PocketXMol/releases/PocketXMol_f4d72bbea387/PocketXMol/docking/README.md.
    rec = next(
        r
        for r in store.json(pocket + "/data/smiles-v1/frozen/test.jsonl")
        if r["pdb_id"] == pdb and r["candidate_id"] == occurrence
    )
    mol = Chem.RemoveHs(Chem.MolFromSmiles(rec["prepared_smiles"]))
    # /storage/penghongen/AdaLigand/Ori_Data/smiles_assets/SMILE_coords/v1/9wup.npz: candidate_ids(K,),coord_offsets(K+1,),coords(sum_N,3)世界XYZÅ; offset切片取FAD A:1103的53重原子. 生产说明: C:/Users/15919/Desktop/AdaLigand/Data_Preprocessing/PocketXmol_compat/README.md及上述docking/README.md.
    reference = store.npz(raw + f"/smiles_assets/SMILE_coords/v1/{pdb}.npz")
    index = int(np.flatnonzero(reference["candidate_ids"] == occurrence)[0])
    start, stop = reference["coord_offsets"][index : index + 2]
    poses = {"gt": reference["coords"][start:stop]}
    # g 取沉积中心 C0。服务器 /storage/penghongen/PocketXMol/sampling/official-SMILES/test/C0
    # 的 occurrences.json 按真实实例编号连接 9wup/2/poses.sdf，评分首位为 sample 22。
    official_root = pocket + "/sampling/official-SMILES/test/C0"
    official = next(
        r for r in store.json(official_root + "/occurrences.json")
        if r["pdb_id"] == pdb and r["occurrence_id"] == occurrence
    )
    # h 取给定 FAD 身份的受控 Find–Build 实验。GT 表示沉积受体，定位中心来自 LS-Find。
    # /storage/penghongen/Adaligand_E2E/test/test_0/inputs/stage3/real_candidates.jsonl
    # 通过预测 blob 4 与 matched_occurrence_id=2 连接真实实例；训练与运行来源见本图 trace.md。
    controlled = "/storage/penghongen/Adaligand_E2E/test/test_0"
    blob_id = 4
    blob = next(
        r for r in store.json(controlled + "/inputs/stage3/real_candidates.jsonl")
        if r["pdb_id"] == pdb and r["source_blob_index"] == blob_id
        and r["candidate_selected"] and r["matched_occurrence_id"] == occurrence
    )
    tuned = next(
        r for r in store.json(controlled + "/evaluation/GT/docking_results.jsonl")
        if r["pdb_id"] == pdb and r["source_blob_index"] == blob_id
        and r["matched_occurrence_id"] == occurrence and r["status"] == "success"
    )
    # 两种编号在此处分开：/local-c1/9wup/4 是预测区域，/C0/9wup/2 是沉积实例。
    tuned_folder = controlled + f"/build/PocketXMol-tuned/GT/test/local-c1/{pdb}/{blob_id}"
    if tuned["output_dir"] != tuned_folder:
        raise ValueError("9WUP 预测口袋的原评价指向不同的构建目录")
    sampling_input = store.json(tuned_folder + "/scientific_input.json")
    ranking = store.json(tuned_folder + "/ranking.json")
    if (
        (sampling_input["pdb_id"], sampling_input["candidate_id"]) != (pdb, blob_id)
        or sampling_input["given_center_xyz_A"] != blob["blob_center_world_xyz_A"]
        or sampling_input["prepared_smiles"] != blob["target_smiles"]
    ):
        raise ValueError("9WUP 的采样中心或给定配体身份与预测 blob 记录不符")
    if (
        (ranking["pdb_id"], ranking["source_blob_index"], ranking["stage"]) != (pdb, blob_id, "local-c1")
        or ranking["top1_sample_index"] != tuned["top1_sample_index"]
    ):
        raise ValueError("9WUP 预测口袋的排名与原评价中的构建条件或 Top-1 编号不符")
    metrics = {
        "official": {
            "sample_index": official["top1_sample_index"],
            "rmsd": official["top1_rmsd_A"],
            "source": official_root + f"/{pdb}/{occurrence}",
        },
        "tuned": {
            "sample_index": tuned["top1_sample_index"],
            "rmsd": tuned["pose_min_rmsd_A"]["1"],
            "source": tuned_folder,
            "source_blob_index": blob_id,
            "protocol": ranking["stage"],
            "given_center_xyz_A": sampling_input["given_center_xyz_A"],
        },
    }
    # 两个 SDF 都以 sample_index 标明采样编号。按原评价和排名取姿态，保留世界 XYZ/Å。
    for name, metric in metrics.items():
        supplier = Chem.ForwardSDMolSupplier(
            BytesIO(store.read_bytes(metric["source"] + "/poses.sdf")), removeHs=False
        )
        pose = next(
            m
            for m in supplier
            if m is not None and m.GetIntProp("sample_index") == metric["sample_index"]
        )
        poses[name] = Chem.RemoveHs(pose).GetConformer().GetPositions()
    if not np.allclose(poses["tuned"], ranking["top1_coords_world_xyz_A"], rtol=0, atol=0.00005):
        raise ValueError("9WUP 预测口袋的 SDF 构象与排名文件的 Top-1 原子坐标不符")
    # /storage/penghongen/Emap2lig/contour_level_20261026/build/build_occurrences.jsonl: 取9wup occurrence2的poses[0]及result_dir, 原评分Top1为blob_4_LIG_27.cif, 不改排名. 生产说明: C:/Users/15919/Desktop/Emap2lig/显式level实验/README.md; 原release/home/penghongen/Feedback/Emap2lig/releases/Emap2lig_3c489443d595/Emap2lig/显式level实验/README.md.
    result = next(
        r
        for r in store.json(emap + "/build/build_occurrences.jsonl")
        if r["pdb_id"] == pdb and r["occurrence_id"] == occurrence
    )
    # /storage/penghongen/Emap2lig/contour_level_20261026/build/build/9wup/2/build_gate_job423330_20261026T202139_a2/preprocess/ligands/LIG.npz的atom_names为化学原子轴; 同launch/build_struct/blob_4/blob_4_LIG_27.cif的_atom_site.label_atom_id连接XYZÅ, 不按CIF行序猜测, 生产说明同上.
    ligand = store.npz(result["result_dir"] + "/preprocess/ligands/LIG.npz")
    cif = MMCIF2Dict(StringIO(store.read_bytes(result["poses"][0]["cif"]).decode("utf-8")))
    coordinates = {
        name: [
            float(cif[field][i])
            for field in ["_atom_site.Cartn_x", "_atom_site.Cartn_y", "_atom_site.Cartn_z"]
        ]
        for i, name in enumerate(cif["_atom_site.label_atom_id"])
    }
    poses["build"] = np.asarray([coordinates[name] for name in ligand["atom_names"].astype(str)])
    # /storage/penghongen/AdaLigand/Ori_Data/parse/9wup/receptor_tokens.npz: coords(R,3)XYZÅ, element/res_type/res_index/atom_name(R,),bond_index(2,B). 仅取res_type<28且距任一展示构象8Å内, 原键索引同步映射; 生产说明: C:/Users/15919/Desktop/AdaLigand/Data_Preprocessing/Ori_Data/README.md.
    receptor = store.npz(raw + f"/parse/{pdb}/receptor_tokens.npz")
    all_pose = np.concatenate(list(poses.values()))
    rc = receptor["coords"]
    keep = (receptor["res_type"] < 28) & (
        np.linalg.norm(rc[:, None, :] - all_pose[None, :, :], axis=2).min(axis=1) < 8
    )
    ids = np.flatnonzero(keep)
    # int(R_all,), 原完整受体原子下标映射到局部原子轴; -1表示不保留, ids给保留的原轴位置.
    mapping = np.full(len(rc), -1)
    mapping[ids] = np.arange(len(ids))
    bonds = receptor["bond_index"]
    bond_keep = keep[bonds].all(axis=0)
    arrays = {
        **poses,
        "element": np.asarray([atom.GetAtomicNum() for atom in mol.GetAtoms()]),
        "bonds": np.asarray(
            [
                [bond.GetBeginAtomIdx(), bond.GetEndAtomIdx(), bond.GetBondTypeAsDouble()]
                for bond in mol.GetBonds()
            ]
        ),
        "receptor_xyz": rc[keep],
        "receptor_element": receptor["element"][keep],
        # int(B_local,2), 两端均保留的键已转为receptor_xyz的局部原子下标.
        "receptor_bonds": mapping[bonds[:, bond_keep]].T,
        "receptor_res_index": receptor["res_index"][keep],
        "receptor_atom_name": receptor["atom_name"][keep],
        # 例如局部原子 99 的完整 token 行与链、主链标志，与本次裁切后的受体坐标同轴。
        "receptor_full_index": ids,
        "receptor_chain_index": receptor["chain_index"][keep],
        "receptor_is_backbone": receptor["is_backbone"][keep],
    }
    # /storage/penghongen/AdaLigand/Ori_Data/density/9wup/exp.npz给origin/voxel_size(3,)XYZÅ及contour_canonical; 同目录exp.npy原密度squeeze后为ZYX. 只裁全部展示构象±9Å, 不改像素值或阈值, 生产说明同上述Ori_Data/README.md和docking/README.md.
    density_meta = store.npz(raw + f"/density/{pdb}/exp.npz")
    density = np.load(store.local_file(raw + f"/density/{pdb}/exp.npy"), mmap_mode="r").squeeze()
    origin, spacing = density_meta["origin"], density_meta["voxel_size"]
    low = np.maximum(np.floor((all_pose.min(0) - 9 - origin) / spacing).astype(int), 0)
    high = np.minimum(
        np.ceil((all_pose.max(0) + 9 - origin) / spacing).astype(int),
        np.asarray(density.shape[::-1]),
    )
    # low/high为XYZ网格区间[low,high), 反转轴后按ZYX切片, 不重新采样体素.
    slices = tuple(slice(l, h) for l, h in zip(low[::-1], high[::-1]))
    arrays.update(
        density=np.asarray(density[slices]),
        origin=origin + low * spacing,
        voxel_size=spacing,
        contour=float(density_meta["contour_canonical"]),
    )
    # /storage/penghongen/AdaLigand/Ori_Data/parse/9wup/occurrences.jsonl: candidate_id=2的原链/残基/配体身份记录, 供metadata显示FAD A:1103, 不用于更换成员, 生产说明同上述Ori_Data/README.md.
    instance = next(
        r
        for r in store.json(raw + f"/parse/{pdb}/occurrences.jsonl")
        if r["candidate_id"] == occurrence
    )
    metadata = {
        "condition": "explicit_emdb_level",
        "pdb_id": pdb,
        "occurrence_id": occurrence,
        "occurrence": instance,
        "metrics": metrics,
        "build": result["poses"][0],
        "sources": list(store.reads),
        "density_slice_xyz": [low.tolist(), high.tolist()],
    }
    output.mkdir(parents=True, exist_ok=True)
    np.savez_compressed(output / "arrays.npz", **arrays)
    (output / "metadata.json").write_text(
        json.dumps(metadata, ensure_ascii=False, indent=2), encoding="utf-8"
    )
    return arrays, metadata
