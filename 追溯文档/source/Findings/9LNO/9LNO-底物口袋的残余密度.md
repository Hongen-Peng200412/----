# 9LNO 与 9LNM 口袋的地图、坐标与原生视角

## 科学读数

9LNO（EMD-63238，3.15 Å）在纯化中未外加底物；9LNM（EMD-63236，2.67 Å）加入 10 mM GABA。9LNO 在 GT、CryoAtom2 两个严格全图运行中都选入区域 1，对应各自全图排序第 2。掩膜的 153 和 132 个体素中有 126 个重合。按 9LNO 已建蛋白重原子计，有 70 个共同体素相距至少 3 Å，其中 23 个超过 9LNO 作者的主图等值 0.438。两份公开半图按相同世界坐标插值。在距区域中心 5–12 Å、距蛋白 3–4.5 Å、距已建非聚合物至少 3 Å 且在两掩膜外的 207 个同网格点中，各半图第 90 百分位为 0.08489 和 0.10113。70 个共同体素中 17 个在两份半图都超过各自阈值，其中有 9 个也在上述 23 个主图阳性点内。空间相邻体素及整图预测均参与选点，这些数量是局部信号的描述性核查。[EMD-63238 原始条目](https://www.ebi.ac.uk/emdb/EMD-63238) · [沉积半图 1](https://ftp.ebi.ac.uk/pub/databases/emdb/structures/EMD-63238/other/emd_63238_half_map_1.map.gz) · [沉积半图 2](https://ftp.ebi.ac.uk/pub/databases/emdb/structures/EMD-63238/other/emd_63238_half_map_2.map.gz)

按 9LNO GT 预测区域质心 12 Å 内、两结构共有的 41 个同编号 Cα 做刚体最小二乘配准，局部 RMSD 为 1.20 Å。将 9LNM 的 A 链 ABU 701 与 NA 706 连同整张 EMD-63236 图以同一变换移至 9LNO 坐标。图 b 只在 9LNO 的密度中叠加这些参照原子，未对 9LNO 精修。七个 GABA 重原子各距 23 个点最近 0.53–1.11 Å；其中 22 个点距至少一个 GABA 重原子不超过 2 Å。Na⁺ 距这 23 点最近 2.02 Å。采用 8 Å、16 Å 或全部共有 Cα 做配准，七个 GABA 重原子仍分别落在两个完整掩膜的 2 Å 内。图 c 使用 9LNM 原图作者等密度 0.351。两份图均按转移的 GABA 与 Na⁺ 周围 3.1 Å 裁出视图。[9LNO](https://www.rcsb.org/structure/9LNO) · [9LNM](https://www.rcsb.org/structure/9LNM) · [EMD-63236](https://www.ebi.ac.uk/emdb/EMD-63236)

9LNO 的两候选均为甾醇，均选 CLR。本图的 GABA 来自另一次实测结构。原作者报告口袋残余密度并提出可能有细胞来源的 GABA，邻近离子、水、小分子及构象异质性也会影响该区域。9LNM 的 GABA/离子以及 9LNO 已注释甾醇提供了同图对照，其指标与筛查的实际预测区域均保存在收据。[研究中的样品制备和未注释密度](https://doi.org/10.1038/s41421-026-00926-0) · [逐点收据与两张图的对照](scientific_receipt.json)

## 原件与目录

本地论文目录的原生会话、PNG 和教程位于 `画图/Chimera/BACKUP/9LNO-posthoc/`，页面布局、命令与收据位于 `画图/画图代码/BACKUP/9LNO-posthoc/`。服务器归档根为 `/storage/penghongen/LigandSeek/ligand_finding_v1/figures/9lno-posthoc/`，其中 `native/` 对应原生会话、PNG 和教程，`public/` 保存两份未经转换的公开半图。源数据清单的每条记录给出科学原件的服务器和 D 盘位置、字节数与 SHA-256。[36 份原件](source_reads.json) · [原生归档校验](server_trace_receipt.json)

9LNO 全图运行的成功尝试分别为 GT 的 `487455-pZurSFV8`、CA2 的 `487455-hXNzrBbJ`；9LNM 对照分别为 GT 的 `487455-JUWokZJW`、CA2 的 `487455-SaOwdRaq`。完整沉积结构是 9LNO/9LNM 的 `inputs/<pdb>/reference.cif`。实际用于 9LNO Find 的两份去配体/预测受体来自相应成功尝试下的 `prepared/receptor.cif`，会话中分别占 7、8 号，默认隐藏。[各次运行的输入与结果文件](source_reads.json)

## 从原件重建视图

在论文仓库根目录打开 PowerShell。下方命令检查冻结原件，复原两份解压实验图和两份输入到 ChimeraX 的二值掩膜，再用已存在的中性原生命令入口执行四组视图。两份实验图的输入为各自原始 `experiment.map.gz`；掩膜按相应全图运行的原区域编号 1，从 `F2_blobs.npz` 的全局 ZYX 坐标索引还原，加入一层空边界。三轴间隔和世界坐标来自同次 Find 的 `exp.npz`，原点在中心加半格。运行输出在临时目录中；本地已归档图形可直接打开。

```powershell
$OutputEncoding = [System.Text.UTF8Encoding]::new($false)
@'
from pathlib import Path
import gzip, json, os, shutil
from TOOLS.runtime.paths import configure_runtime
configure_runtime(Path.cwd())
import mrcfile
import numpy as np
from TOOLS.chimerax.native_commands import render_session
from TOOLS.server_io.source import verify_sources

figure = Path("画图/画图代码/BACKUP/9LNO-posthoc")
work = Path(os.environ["TEMP"]) / "ligandseek-posthoc-examination/9lno-posthoc"
work.mkdir(parents=True, exist_ok=True)
sources = json.loads((figure / "source_reads.json").read_text("utf8"))
verify_sources(work, sources)
for case in ("9lno", "9lnm"):
    source, = [Path(x["local"]) for x in sources if x["remote"].endswith(f"/inputs/{case}/experiment.map.gz")]
    with gzip.open(source, "rb") as raw, (work / (case + ".map")).open("wb") as out:
        shutil.copyfileobj(raw, out)

for receptor in ("gt", "ca2"):
    paths = [Path(x["local"]) for x in sources if f"/experiments/9lno/strict/{receptor}/" in x["remote"]]
    regions, = [path for path in paths if path.name == "F2_blobs.npz"]
    coordinates, = [path for path in paths if path.name == "exp.npz"]
    with np.load(regions) as data, np.load(coordinates) as grid:
        index, = np.flatnonzero(data["blob_index"] == 1)
        start, end = data["voxel_offsets"][index:index + 2]
        voxels = data["voxel_index_global_zyx"][start:end]
        corner = voxels.min(0) - 1
        array = np.zeros(voxels.max(0) - corner + 2, dtype=np.float32)
        array[tuple((voxels - corner).T)] = 1
        with mrcfile.new(work / (receptor + "-blob.mrc"), overwrite=True) as dest:
            dest.set_data(array)
            dest.voxel_size = tuple(grid["voxel_size"])
            dest.header.origin = tuple(grid["origin"] + (corner[::-1] + 0.5) * grid["voxel_size"])
            dest.update_header_stats()

shutil.copyfile(figure / "commands.json", work / "commands.json")
for panel in ("initial", "region", "residual", "bound"):
    render_session(work, panel)
'@ | D:/Anaconda/python.exe -B -X utf8 -
```

原生 PNG 为 1200 × 900。再开核验时将临时解压图和掩膜移出原位置，逐个恢复四份会话，核对完整地图和掩膜数组哈希与坐标轴、两份结构及两份地图所用的变换、GABA 和 Na⁺ 的身份／显示／坐标、三个视角的相机和逐像素输出。[原生命令原表](commands.json) · [重开测试收据](reopening.json)
