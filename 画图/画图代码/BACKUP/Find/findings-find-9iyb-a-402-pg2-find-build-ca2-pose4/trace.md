# findings-find-9iyb-a-402-pg2-find-build-ca2-pose4 数据追溯

9IYB v1.0 的早期公开坐标在此处缺少前列腺素 D2（PG2），9IYB v2.0 在 A 链 402 处列出这一份配体。LigandSeek 用由 CryoAtom2 从早版序列建出的受体搜索 EMD-60994 全图（2.82 Å）。与该实例配对的区域编号为 0，在全图排第 1，首次进入 100% 检查预算。区域中被参考实例覆盖的体素占 57.6%，参考实例中被区域覆盖的体素占 82.5%，两者均达到 30%。该区域通过 Find 的默认前景阈值。这项 Find + Build 实验用晚版实例对 Find 区域作事后配对，再给定 PG2 身份，从实际预测区域中心建模。中下图青绿色显示原排名第 4 位、前五中距参照最近的姿态。按完整配体的对称等价重原子在地图坐标系内比较，RMSD 为 1.455 Å，低于 2 Å。前五中的这一项用了晚版坐标作回顾性挑选。已核查的 4 个手性中心中，2 个与参照相反（C12, C15）。选图只依据原始排名和 RMSD。

## 服务器原件

本地镜像位于 `D:/AdaLigand_LigandFinding/server`，下接服务器原路径。原始结果中的实例键为 `9iyb-A-402-PG2`，Find 区域编号为 `0`。姿态读取原始多分子 SDF 中从零开始的第 36 条记录，模型排序第 4。

- `/storage/penghongen/LigandSeek/ligand_finding_v1/supplement_20261122/9iyb/find-build/ca2/attempts/487453-first/result.json`
- `/storage/penghongen/LigandSeek/ligand_finding_v1/inputs/9iyb/sites.json`
- `/storage/penghongen/LigandSeek/ligand_finding_v1/inputs/9iyb/provenance.json`
- `/storage/penghongen/LigandSeek/ligand_finding_v1/supplement_20261122/9iyb/find-build/ca2/attempts/487453-first/predictions/find.json`
- `/storage/penghongen/LigandSeek/ligand_finding_v1/inputs/9iyb/experiment.map.gz`
- `/storage/penghongen/LigandSeek/ligand_finding_v1/inputs/9iyb/old.cif`
- `/storage/penghongen/LigandSeek/ligand_finding_v1/inputs/9iyb/reference.cif`
- `/storage/penghongen/LigandSeek/ligand_finding_v1/experiments/9iyb/strict/ca2/attempts/487453-4Lc1TUwl/prepared/receptor.cif`
- `/storage/penghongen/LigandSeek/ligand_finding_v1/experiments/9iyb/strict/ca2/attempts/487453-4Lc1TUwl/prepared/sim.npy`
- `/storage/penghongen/LigandSeek/ligand_finding_v1/supplement_20261122/9iyb/find-build/ca2/attempts/487453-first/predictions/find/blobs/F2_blobs.npz`
- `/storage/penghongen/LigandSeek/ligand_finding_v1/supplement_20261122/9iyb/find-build/ca2/attempts/487453-first/predictions/find/inputs/density/9iyb/exp.npz`
- `/storage/penghongen/LigandSeek/ligand_finding_v1/supplement_20261122/9iyb/find-build/ca2/attempts/487453-first/predictions/build/0/poses.sdf`
- `/storage/penghongen/LigandSeek/ligand_finding_v1/supplement_20261122/9iyb/find-build/ca2/attempts/487453-first/poses.json`
- `/storage/penghongen/LigandSeek/ligand_finding_v1/supplement_20261122/9iyb/find-build/ca2/attempts/487453-first/predictions/build/0/ranking.json`

## 已登记的服务器追溯报告

- `/storage/penghongen/LigandSeek/ligand_finding_v1/supplement_20261122/figures/9iyb/find-build/ca2/trace.md`
- `/storage/penghongen/LigandSeek/ligand_finding_v1/supplement_20261122/figures/history_panels/9iyb/trace.md`

## 模型、图面和实验记录

[逐图相机和本地输入](native.json)登记了模型编号、可见对象、视角、相机尺度和框选坐标。[页面声明](page.json)记录服务器证据和每幅最终会话。[早版存档](https://files-versioned.wwpdb.org/pdb_versioned/data/entries/iy/pdb_00009iyb/pdb_00009iyb_xyz_v1-0.cif.gz) · [后版存档](https://files-versioned.wwpdb.org/pdb_versioned/data/entries/iy/pdb_00009iyb/pdb_00009iyb_xyz_v2-0.cif.gz)

## 本地同文的实验说明

服务器上的原始说明在本地逐字节保存。[9IYB-find-build-ca2-补充](<../../../../../追溯文档/source/Findings/9IYB/9IYB-find-build-ca2-补充.md>) · [历史配体简图-9IYB](<../../../../../追溯文档/source/Findings/9IYB/历史配体简图-9IYB.md>)。
