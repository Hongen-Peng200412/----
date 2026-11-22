# findings-find-8pqv-a-4701-adp-strict-ca2-pose2 数据追溯

8PQV v1.1 的早期公开坐标在此处缺少ADP（ADP），8PQV v2.0 在 A 链 4701 处列出这一份配体。作者报告首次上传时已经建模这些核苷酸，此例展示公开坐标的遗漏。LigandSeek 用由 CryoAtom2 从早版序列建出的受体搜索 EMD-17825 全图（4 Å）。与该实例配对的区域编号为 3，在全图排第 4，首次进入 100% 检查预算。区域中被参考实例覆盖的体素占 73.3%，参考实例中被区域覆盖的体素占 72.5%，两者均达到 30%。该区域通过 Find 的默认前景阈值。Match 在此预测区域比较候选并选出 ADP，各候选得分（由高到低）为 ADP 4.375, ANP 3, ATP 2.625。首选与后版的化学骨架一致。中下图青绿色显示原排名第 2 位、前五中距参照最近的姿态。按完整配体的对称等价重原子在地图坐标系内比较，RMSD 为 0.916 Å，低于 2 Å。前五中的这一项用了晚版坐标作回顾性挑选。选图只依据原始排名和 RMSD。Build 的位点来自这次全图搜索的预测区域中心，进入 Build 的身份为实际匹配结果 ADP。

## 服务器原件

本地镜像位于 `D:/AdaLigand_LigandFinding/server`，下接服务器原路径。原始结果中的实例键为 `8pqv-A-4701-ADP`，Find 区域编号为 `3`。姿态读取原始多分子 SDF 中从零开始的第 8 条记录，模型排序第 2。

- `/storage/penghongen/LigandSeek/ligand_finding_v1/experiments/8pqv/strict/ca2/attempts/489825-hnTbp1E5/sites.json`
- `/storage/penghongen/LigandSeek/ligand_finding_v1/inputs/8pqv/sites.json`
- `/storage/penghongen/LigandSeek/ligand_finding_v1/inputs/8pqv/provenance.json`
- `/storage/penghongen/LigandSeek/ligand_finding_v1/experiments/8pqv/strict/ca2/attempts/489825-hnTbp1E5/predictions/find.json`
- `/storage/penghongen/LigandSeek/ligand_finding_v1/inputs/8pqv/experiment.map.gz`
- `/storage/penghongen/LigandSeek/ligand_finding_v1/inputs/8pqv/old.cif`
- `/storage/penghongen/LigandSeek/ligand_finding_v1/inputs/8pqv/reference.cif`
- `/storage/penghongen/LigandSeek/ligand_finding_v1/experiments/8pqv/strict/ca2/attempts/489825-hnTbp1E5/prepared/receptor.cif`
- `/storage/penghongen/LigandSeek/ligand_finding_v1/experiments/8pqv/strict/ca2/attempts/489825-hnTbp1E5/prepared/sim.npy`
- `/storage/penghongen/LigandSeek/ligand_finding_v1/experiments/8pqv/strict/ca2/attempts/489825-hnTbp1E5/predictions/find/blobs/F2_blobs.npz`
- `/storage/penghongen/LigandSeek/ligand_finding_v1/experiments/8pqv/strict/ca2/attempts/489825-hnTbp1E5/predictions/find/inputs/density/8pqv/exp.npz`
- `/storage/penghongen/LigandSeek/ligand_finding_v1/experiments/8pqv/strict/ca2/attempts/489825-hnTbp1E5/predictions/build/3/poses.sdf`
- `/storage/penghongen/LigandSeek/ligand_finding_v1/experiments/8pqv/strict/ca2/attempts/489825-hnTbp1E5/predictions/run.json`
- `/storage/penghongen/LigandSeek/ligand_finding_v1/experiments/8pqv/strict/ca2/attempts/489825-hnTbp1E5/predictions/match.json`
- `/storage/penghongen/LigandSeek/ligand_finding_v1/experiments/8pqv/strict/ca2/attempts/489825-hnTbp1E5/predictions/build/3/ranking.json`

## 已登记的服务器追溯报告

- `/storage/penghongen/LigandSeek/ligand_finding_v1/figures/8pqv/scientific_analysis/trace.md`
- `/storage/penghongen/LigandSeek/ligand_finding_v1/supplement_20261122/figures/history_panels/8pqv/trace.md`

## 模型、图面和实验记录

[逐图相机和本地输入](native.json)登记了模型编号、可见对象、视角、相机尺度和框选坐标。[页面声明](page.json)记录服务器证据和每幅最终会话。[早版存档](https://files-versioned.wwpdb.org/pdb_versioned/data/entries/pq/pdb_00008pqv/pdb_00008pqv_xyz_v1-1.cif.gz) · [后版存档](https://files-versioned.wwpdb.org/pdb_versioned/data/entries/pq/pdb_00008pqv/pdb_00008pqv_xyz_v2-0.cif.gz)

## 本地同文的实验说明

服务器上的原始说明在本地逐字节保存。[8PQV-公开条目遗失的四个核苷酸](<../../../../../追溯文档/source/Findings/8PQV/8PQV-公开条目遗失的四个核苷酸.md>) · [历史配体简图-8PQV](<../../../../../追溯文档/source/Findings/8PQV/历史配体简图-8PQV.md>)。
