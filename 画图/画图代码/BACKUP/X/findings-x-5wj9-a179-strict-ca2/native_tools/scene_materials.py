"""从实验图和冻结的模型输出生成 X 类科学页的 ChimeraX 显示材料."""

from pathlib import Path
import json
import os

import mrcfile
import numpy as np
from Bio.PDB.MMCIF2Dict import MMCIF2Dict


MIRROR = Path(
    os.environ.get("LIGANDSEEK_SOURCE_MIRROR", "D:/AdaLigand_LigandFinding/server")
)


def local(server_path: str) -> Path:
    """把服务器绝对路径映射到本机原件镜像."""
    return MIRROR / server_path.lstrip("/")


def write_mrc(path: Path, values, spacing_xyz, first_xyz):
    """保存 ZYX 密度或二值掩膜数组, 将首格点的世界 XYZ 坐标和三轴步长写入 MRC 头."""
    with mrcfile.new(path, overwrite=True) as volume:
        volume.set_data(np.asarray(values, dtype=np.float32, order="C"))
        volume.voxel_size = tuple(spacing_xyz)
        volume.header.origin = tuple(first_xyz)


def write_find_mask(scene: dict, output: Path):
    """将指定连通区的原始体素写为局部 MRC, 返回该区域所有体素中心的质心 (Å)."""
    with np.load(local(scene["raw_mask"])) as data, np.load(
        local(scene["grid"])
    ) as grid:
        # voxel_offsets 指向拼接后的全图体素表, 这里的 (N,3) 数组按 Z、Y、X 排列.
        region_index = int(np.flatnonzero(data["blob_index"] == scene["blob"])[0])
        start, stop = data["voxel_offsets"][region_index : region_index + 2]
        indices_zyx = data["voxel_index_global_zyx"][start:stop]
        spacing = np.broadcast_to(grid["voxel_size"], (3,))
        # 正式网格原点是角点, 加半个体素得到第一个采样点的世界 XYZ 坐标.
        first_xyz = grid["origin"] + 0.5 * spacing
        lower = indices_zyx.min(axis=0) - 2
        upper = indices_zyx.max(axis=0) + 3
        mask = np.zeros(upper - lower, np.uint8)
        mask[tuple((indices_zyx - lower).T)] = 1
        write_mrc(output, mask, spacing, first_xyz + lower[::-1] * spacing)
        return first_xyz + indices_zyx.mean(axis=0)[::-1] * spacing


def write_density_crop(raw, center_xyz, output: Path):
    """从原始 MRC 切出中心三轴各 ±15 Å 的实验密度, 保持初始强度和世界位置."""
    spacing = np.asarray(raw.voxel_size.item())
    first_xyz = np.asarray(raw.header.origin.item())
    # MRC 的列、行、层分别对应 MAPC、MAPR、MAPS 指定的物理轴, 轴编号从 1 开始.
    storage_axes = (
        np.array([raw.header.mapc, raw.header.mapr, raw.header.maps], dtype=int) - 1
    )
    if not first_xyz.any():
        starts = np.array([raw.header.nxstart, raw.header.nystart, raw.header.nzstart])
        first_xyz[storage_axes] = starts * spacing[storage_axes]
    center_grid_xyz = (center_xyz - first_xyz) / spacing
    center_crs = center_grid_xyz[storage_axes]
    halfwidth_crs = 15 / spacing[storage_axes]
    lower = np.maximum(0, np.floor(center_crs - halfwidth_crs).astype(int))
    upper = np.minimum(
        raw.data.shape[::-1], np.ceil(center_crs + halfwidth_crs).astype(int) + 1
    )
    # 数组按层、行、列读取, 将裁块变换为输出约定的 ZYX 顺序.
    slices = tuple(slice(start, stop) for start, stop in zip(lower[::-1], upper[::-1]))
    crop = raw.data[slices].transpose(np.argsort(storage_axes[::-1])[::-1])
    crop_origin = first_xyz + lower[np.argsort(storage_axes)] * spacing
    write_mrc(output, crop, spacing, crop_origin)


def pdb_atom(serial, name, residue, chain, number, xyz, element, hetero=False):
    """将一个重原子的世界坐标转换为固定字段 PDB 行, 显示精度为 0.001 Å."""
    record = "HETATM" if hetero else "ATOM  "
    atom = (" " + name).ljust(4) if len(name) < 4 else name
    return (
        f"{record}{serial:5d} {atom:4} {residue:>3} {chain[:1]:1}{number:4d}    "
        f"{xyz[0]:8.3f}{xyz[1]:8.3f}{xyz[2]:8.3f}{1.:6.2f}{20.:6.2f}          {element:>2}\n"
    )


def write_residues(source: Path, center_xyz, output: Path, selected=None):
    """输出局部口袋的完整残基, 或从沉积模型提取指定链和残基编号的标记原子."""
    model = MMCIF2Dict(source)
    atoms = {
        key.removeprefix("_atom_site."): value
        for key, value in model.items()
        if key.startswith("_atom_site.")
    }
    # xyz 是 (n_atoms,3) 的沉积或推理受体世界坐标, CIF 的作者链编号可多于一字符.
    xyz = np.array([atoms["Cartn_x"], atoms["Cartn_y"], atoms["Cartn_z"]], float).T
    residues = list(
        zip(atoms["auth_asym_id"], atoms["auth_seq_id"], atoms["label_comp_id"])
    )
    distance = np.linalg.norm(xyz - center_xyz, axis=1)
    if selected is None:
        pocket = {residues[i] for i in np.flatnonzero(distance <= 13.0)}
        indices = [i for i, residue in enumerate(residues) if residue in pocket]
        chains = dict.fromkeys(residues[i][0] for i in indices)
        aliases = dict(
            zip(
                chains, "ABCDEFGHIJKLMNOPQRSTUVWXYZabcdefghijklmnopqrstuvwxyz0123456789"
            )
        )
    else:
        wanted = {(chain, str(number)) for chain, number in selected}
        indices = [
            i
            for i, residue in enumerate(residues)
            if residue[:2] in wanted and distance[i] < 25
        ]
        aliases = {residues[i][0]: residues[i][0] for i in indices}
    lines = []
    for serial, index in enumerate(indices, start=1):
        chain, number, residue_name = residues[index]
        lines.append(
            pdb_atom(
                serial,
                atoms["label_atom_id"][index],
                residue_name,
                aliases[chain],
                int(number),
                xyz[index],
                atoms["type_symbol"][index],
                selected is None and atoms["group_PDB"][index] == "HETATM",
            )
        )
    output.write_text("".join(lines) + "END\n", encoding="ascii")


def prepare(declaration: Path, raw, materials: Path, output: Path):
    """按单页声明制备地图、受体及可选的候选/参照姿态, 返回原生绘图的文件路径."""
    scene = json.loads(declaration.read_bytes())
    materials.mkdir(parents=True, exist_ok=True)
    output.mkdir(parents=True, exist_ok=True)
    center = scene["center"]
    if scene["blob"] is not None:
        predicted_center = write_find_mask(scene, materials / "find.mrc")
        if center is None:
            center = predicted_center
    center_xyz = np.asarray(center, dtype=float)
    write_density_crop(raw, center_xyz, materials / "density.mrc")
    if scene["receptor"]:
        write_residues(local(scene["receptor"]), center_xyz, materials / "pocket.pdb")
    if scene.get("highlight"):
        deposited = local(scene.get("deposited") or scene["receptor"])
        write_residues(
            deposited, center_xyz, materials / "markers.pdb", scene["highlight"]
        )
    if scene.get("pose_file"):
        # pose_index 来自正式排名内的 SDF 索引, 直接取原记录并保留标题行、坐标及键表.
        records = local(scene["pose_file"]).read_text(encoding="utf-8").split("$$$$\n")
        model = records[scene["pose_index"]]
        (materials / "prediction.sdf").write_text(
            model.rstrip() + "\n$$$$\n", encoding="utf-8"
        )
    if scene.get("atoms"):
        # 坐标已由该页冻结记录中的受体配准变换转入目标图, 同图作者坐标直接沿用.
        # xyz 是 (n_heavy,3) 世界坐标, 标签及元素顺序对应输入配体中的原子顺序.
        reference = scene["atoms"]
        lines = [
            pdb_atom(i, name, reference["name"][:3], "R", 1, xyz, element, True)
            for i, (name, xyz, element) in enumerate(
                zip(reference["labels"], reference["xyz"], reference["elements"]),
                start=1,
            )
        ]
        (materials / "reference.pdb").write_text(
            "".join(lines) + "END\n", encoding="ascii"
        )
    return {
        **scene,
        "d": materials.as_posix(),
        "out": output.as_posix(),
        "receptor_path": (
            local(scene["receptor"]).as_posix() if scene["receptor"] else None
        ),
    }
