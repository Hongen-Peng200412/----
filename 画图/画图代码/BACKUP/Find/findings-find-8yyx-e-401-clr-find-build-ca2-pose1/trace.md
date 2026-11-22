# findings-find-8yyx-e-401-clr-find-build-ca2-pose1 数据追溯

8YYX v1.0 的早期公开坐标在此处缺少胆固醇（CLR），8YYX v2.1 在 E 链 401 处列出这一份配体。早版编号同为 E401 的白三烯与该胆固醇相隔 12.51 Å（最近重原子）。LigandSeek 用由 CryoAtom2 从早版序列建出的受体搜索 EMD-39682 全图（2.84 Å）。与该实例配对的区域编号为 0，在全图排第 1，首次进入 100% 检查预算。区域中被参考实例覆盖的体素占 83.5%，参考实例中被区域覆盖的体素占 61.0%，两者均达到 30%。该区域低于 Find 默认前景阈值，在按排名扩查候选时找到。这项 Find + Build 实验用晚版实例对 Find 区域作事后配对，再给定 CLR 身份，从实际预测区域中心建模。中下图青绿色显示模型首选也是原排名前五中距参照最近的姿态。按完整配体的对称等价重原子在地图坐标系内比较，RMSD 为 2.085 Å，处于 2 至不足 3 Å 的区间。已核查的 8 个手性中心中，7 个与参照相反（C3, C8, C9, C10, C13, C14, C17）。选图只依据原始排名和 RMSD。

## 服务器原件

本地镜像位于 `D:/AdaLigand_LigandFinding/server`，下接服务器原路径。原始结果中的实例键为 `8yyx-E-401-CLR`，Find 区域编号为 `0`。姿态读取原始多分子 SDF 中从零开始的第 2 条记录，模型排序第 1。

- `/storage/penghongen/LigandSeek/ligand_finding_v1/supplement_20261122/8yyx/find-build/ca2/attempts/487453-first/result.json`
- `/storage/penghongen/LigandSeek/ligand_finding_v1/inputs/8yyx/sites.json`
- `/storage/penghongen/LigandSeek/ligand_finding_v1/inputs/8yyx/provenance.json`
- `/storage/penghongen/LigandSeek/ligand_finding_v1/supplement_20261122/8yyx/find-build/ca2/attempts/487453-first/predictions/find.json`
- `/storage/penghongen/LigandSeek/ligand_finding_v1/inputs/8yyx/experiment.map.gz`
- `/storage/penghongen/LigandSeek/ligand_finding_v1/inputs/8yyx/old.cif`
- `/storage/penghongen/LigandSeek/ligand_finding_v1/inputs/8yyx/reference.cif`
- `/storage/penghongen/LigandSeek/ligand_finding_v1/experiments/8yyx/strict/ca2/attempts/489825-RW0yjNIe/prepared/receptor.cif`
- `/storage/penghongen/LigandSeek/ligand_finding_v1/experiments/8yyx/strict/ca2/attempts/489825-RW0yjNIe/prepared/sim.npy`
- `/storage/penghongen/LigandSeek/ligand_finding_v1/supplement_20261122/8yyx/find-build/ca2/attempts/487453-first/predictions/find/blobs/F2_blobs.npz`
- `/storage/penghongen/LigandSeek/ligand_finding_v1/supplement_20261122/8yyx/find-build/ca2/attempts/487453-first/predictions/find/inputs/density/8yyx/exp.npz`
- `/storage/penghongen/LigandSeek/ligand_finding_v1/supplement_20261122/8yyx/find-build/ca2/attempts/487453-first/predictions/build/0/poses.sdf`
- `/storage/penghongen/LigandSeek/ligand_finding_v1/supplement_20261122/8yyx/find-build/ca2/attempts/487453-first/poses.json`
- `/storage/penghongen/LigandSeek/ligand_finding_v1/supplement_20261122/8yyx/find-build/ca2/attempts/487453-first/predictions/build/0/ranking.json`

## 已登记的服务器追溯报告

- `/storage/penghongen/LigandSeek/ligand_finding_v1/supplement_20261122/figures/8yyx/find-build/ca2/trace.md`
- `/storage/penghongen/LigandSeek/ligand_finding_v1/supplement_20261122/figures/history_panels/8yyx/trace.md`

## 模型、图面和实验记录

[逐图相机和本地输入](native.json)登记了模型编号、可见对象、视角、相机尺度和框选坐标。[页面声明](page.json)记录服务器证据和每幅最终会话。[早版存档](https://files-versioned.wwpdb.org/pdb_versioned/data/entries/yy/pdb_00008yyx/pdb_00008yyx_xyz_v1-0.cif.gz) · [后版存档](https://files-versioned.wwpdb.org/pdb_versioned/data/entries/yy/pdb_00008yyx/pdb_00008yyx_xyz_v2-1.cif.gz)

## 本地同文的实验说明

服务器上的原始说明在本地逐字节保存。[8YYX-find-build-ca2-补充](<../../../../../追溯文档/source/Findings/8YYX/8YYX-find-build-ca2-补充.md>) · [历史配体简图-8YYX](<../../../../../追溯文档/source/Findings/8YYX/历史配体简图-8YYX.md>)。
