"""将一页登记的原始实验图、模拟图、Find 体素和姿态恢复为 ChimeraX 输入."""

import gzip
import json
import shutil
import sys
from pathlib import Path
from tempfile import NamedTemporaryFile
from contextlib import contextmanager

import mrcfile
import numpy as np


@contextmanager
def complete_file(path):
    """先写同目录临时文件. 地图完整关闭后替换目标, 避免重试时读入半张图."""
    with NamedTemporaryFile(dir=path.parent, suffix=".part", delete=False) as temporary:
        staging = Path(temporary.name)
    try:
        yield staging
        staging.replace(path)
    finally:
        staging.unlink(missing_ok=True)


def write_map(path, density, origin, spacing):
    """写出 ZYX 密度数组, 在 MRC 头中登记 XYZ 首体素中心和步长, 单位为 Å."""
    with complete_file(path) as staging, mrcfile.new(staging, overwrite=True) as output:
        output.set_data(np.ascontiguousarray(density, dtype=np.float32))
        output.voxel_size = tuple(float(step) for step in spacing)
        output.header.origin = tuple(float(value) for value in origin)


def restore_page(manifest):
    """从 native.json 复原一页所需的地图及指定构象.

    inputs 给出原服务器文件在 D 盘逐字节镜像中的地址. grid 保存 XYZ 原点和体素步长.
    regions 保存每个预测区域在全图中的整数体素坐标, pose 源是按原始顺序存放构象的 SDF.
    maps 列出每项在当前论文根下的输出地址. 仅含 pose 键的页面提取 sdf_index 指定的原构象.
    """
    # 例如 8XXV 的实验图在 /storage/penghongen/LigandSeek/ligand_finding_v1/inputs/8xxv/experiment.map.gz.
    # native.json 的 inputs 保留同一原件在 D:/AdaLigand_LigandFinding/server 下的完整路径.
    spec = json.loads(manifest.read_text(encoding="utf-8"))
    inputs = {name: Path(value) for name, value in spec["inputs"].items()}
    project = Path(__file__).resolve().parents[5]
    maps = {name: project / value for name, value in spec["maps"].items()}
    for path in maps.values():
        path.parent.mkdir(parents=True, exist_ok=True)
    if not maps["primary"].exists():
        with complete_file(maps["primary"]) as staging, gzip.open(inputs["primary"], "rb") as source, staging.open("wb") as out:
            shutil.copyfileobj(source, out)
    with np.load(inputs["grid"]) as grid:
        spacing = grid["voxel_size"]
        # 规范网格的 origin 属于体素外缘; ChimeraX 的 origin 指首体素中心.
        origin = grid["origin"] + 0.5 * spacing
    if not maps["simulated"].exists():
        # sim.npy 的形状为 (1, Z, Y, X). 去除受体密度的单通道轴后写为 ZYX 地图.
        density = np.load(inputs["simulated"], mmap_mode="r").squeeze(0)
        write_map(maps["simulated"], density, origin, spacing)
    if not maps["region"].exists():
        with np.load(inputs["regions"]) as blobs:
            blob_position = np.flatnonzero(blobs["blob_index"] == spec["blob"]).item()
            # voxel_offsets 长度为区域数 + 1; 切片给出该区域所有体素在总坐标表中的区间.
            start, end = blobs["voxel_offsets"][blob_position : blob_position + 2]
            # voxel_index_global_zyx 的形状为 (N, 3), 每行是原图中的整数 (z, y, x).
            voxels = blobs["voxel_index_global_zyx"][start:end].astype(np.int64)
        # 整个区域的全部体素及一圈空白边缘; 不按晚版配体的位置裁切.
        low = voxels.min(axis=0) - 1
        high = voxels.max(axis=0) + 2
        mask = np.zeros(high - low, dtype=np.float32)
        # 局部地图取值为 0 或 1. 原全图坐标减 low 得到掩膜内的 ZYX 索引.
        mask[tuple((voxels - low).T)] = 1.0
        # MRC 的首体素中心使用 XYZ, 因此将 ZYX 下界倒序后换算为 Å.
        write_map(maps["region"], mask, origin + spacing * low[::-1], spacing)
    if "pose" in maps:
        extract_pose(inputs["poses"], spec["sdf_index"], maps["pose"])


def extract_pose(source_file, selected_index, output_file):
    """按以零为起点的记录编号, 原样复制一个 SDF 分子段及其终止符."""
    index = 0
    record = []
    with source_file.open("rb") as source:
        for line in source:
            record.append(line)
            if line.strip() != b"$$$$":
                continue
            if index == selected_index:
                with complete_file(output_file) as staging:
                    staging.write_bytes(b"".join(record))
                return
            record.clear()
            index += 1
    raise ValueError(f"SDF 缺少原始记录 {selected_index}")


if __name__ == "__main__":
    manifest = Path(sys.argv[1]).resolve()
    specification = json.loads(manifest.read_text(encoding="utf-8"))
    owners = {manifest.parent / v.get("source_manifest", manifest.name) for v in specification["views"]}
    for owner in sorted(owners):
        restore_page(owner)
