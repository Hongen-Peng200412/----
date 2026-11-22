# findings-find-6ffc-a-703-clr-strict-ca2-pose2 数据追溯

6FFC v1.3 的早期公开坐标在此处缺少胆固醇（CLR），6HIJ v1.2 在 A 链 703 处列出这一份配体。LigandSeek 用由 CryoAtom2 从早版序列建出的受体搜索 EMD-4256 全图（3.56 Å）。与该实例配对的区域编号为 5，在全图排第 6，首次进入 100% 检查预算。区域中被参考实例覆盖的体素占 93.2%，参考实例中被区域覆盖的体素占 56.3%，两者均达到 30%。该区域低于 Find 默认前景阈值，在按排名扩查候选时找到。Match 在此预测区域比较候选并选出 CLR，各候选得分（由高到低）为 CLR 3.15625, PEE 2.76562, BWQ 1.38281。首选与后版的化学骨架一致。中下图青绿色显示原排名第 2 位、前五中距参照最近的姿态。按完整配体的对称等价重原子在地图坐标系内比较，RMSD 为 0.938 Å，低于 2 Å。前五中的这一项用了晚版坐标作回顾性挑选。选图只依据原始排名和 RMSD。Build 的位点来自这次全图搜索的预测区域中心，进入 Build 的身份为实际匹配结果 CLR。在 8 个手性中心中，有 2 个与晚版参照相反（C3, C20）。

## 服务器原件

本地镜像位于 `D:/AdaLigand_LigandFinding/server`，下接服务器原路径。原始结果中的实例键为 `6ffc-A-703-CLR`，Find 区域编号为 `5`。姿态读取原始多分子 SDF 中从零开始的第 7 条记录，模型排序第 2。

- `/storage/penghongen/LigandSeek/ligand_finding_v1/experiments/6ffc/strict/ca2/attempts/489825-M7fop5XM/sites.json`
- `/storage/penghongen/LigandSeek/ligand_finding_v1/inputs/6ffc/sites.json`
- `/storage/penghongen/LigandSeek/ligand_finding_v1/inputs/6ffc/provenance.json`
- `/storage/penghongen/LigandSeek/ligand_finding_v1/experiments/6ffc/strict/ca2/attempts/489825-M7fop5XM/predictions/find.json`
- `/storage/penghongen/LigandSeek/ligand_finding_v1/inputs/6ffc/experiment.map.gz`
- `/storage/penghongen/LigandSeek/ligand_finding_v1/inputs/6ffc/old.cif`
- `/storage/penghongen/LigandSeek/ligand_finding_v1/inputs/6ffc/reference.cif`
- `/storage/penghongen/LigandSeek/ligand_finding_v1/experiments/6ffc/strict/ca2/attempts/489825-M7fop5XM/prepared/receptor.cif`
- `/storage/penghongen/LigandSeek/ligand_finding_v1/experiments/6ffc/strict/ca2/attempts/489825-M7fop5XM/prepared/sim.npy`
- `/storage/penghongen/LigandSeek/ligand_finding_v1/experiments/6ffc/strict/ca2/attempts/489825-M7fop5XM/predictions/find/blobs/F2_blobs.npz`
- `/storage/penghongen/LigandSeek/ligand_finding_v1/experiments/6ffc/strict/ca2/attempts/489825-M7fop5XM/predictions/find/inputs/density/6ffc/exp.npz`
- `/storage/penghongen/LigandSeek/ligand_finding_v1/experiments/6ffc/strict/ca2/attempts/489825-M7fop5XM/predictions/build/5/poses.sdf`
- `/storage/penghongen/LigandSeek/ligand_finding_v1/experiments/6ffc/strict/ca2/attempts/489825-M7fop5XM/predictions/run.json`
- `/storage/penghongen/LigandSeek/ligand_finding_v1/experiments/6ffc/strict/ca2/attempts/489825-M7fop5XM/predictions/match.json`
- `/storage/penghongen/LigandSeek/ligand_finding_v1/experiments/6ffc/strict/ca2/attempts/489825-M7fop5XM/predictions/build/5/ranking.json`

## 已登记的服务器追溯报告

- `/storage/penghongen/LigandSeek/ligand_finding_v1/figures/6ffc/trace.md`
- `/storage/penghongen/LigandSeek/ligand_finding_v1/supplement_20261122/figures/history_panels/6ffc/trace.md`

## 模型、图面和实验记录

[逐图相机和本地输入](native.json)登记了模型编号、可见对象、视角、相机尺度和框选坐标。[页面声明](page.json)记录服务器证据和每幅最终会话。[早版存档](https://files-versioned.wwpdb.org/pdb_versioned/data/entries/ff/pdb_00006ffc/pdb_00006ffc_xyz_v1-3.cif.gz) · [后版存档](https://files-versioned.wwpdb.org/pdb_versioned/data/entries/hi/pdb_00006hij/pdb_00006hij_xyz_v1-2.cif.gz)

## 本地同文的实验说明

服务器上的原始说明在本地逐字节保存。[6FFC-胆固醇B702位点与手性](<../../../../../追溯文档/source/Findings/6FFC/6FFC-胆固醇B702位点与手性.md>) · [历史配体简图-6FFC](<../../../../../追溯文档/source/Findings/6FFC/历史配体简图-6FFC.md>)。
