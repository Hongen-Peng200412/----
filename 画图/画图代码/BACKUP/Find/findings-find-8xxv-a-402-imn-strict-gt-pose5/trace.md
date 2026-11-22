# findings-find-8xxv-a-402-imn-strict-gt-pose5 数据追溯

8XXV v1.0 的早期公开坐标在此处缺少吲哚美辛（IMN），8XXV v2.0 在 A 链 402 处列出这一份配体。LigandSeek 用从早版坐标取出的去配体受体搜索 EMD-38762 全图（2.33 Å）。与该实例配对的区域编号为 0，在全图排第 1，首次进入 100% 检查预算。区域中被参考实例覆盖的体素占 84.4%，参考实例中被区域覆盖的体素占 55.7%，两者均达到 30%。该区域通过 Find 的默认前景阈值。Match 在此预测区域比较候选并选出 IMN，各候选得分（由高到低）为 IMN 4.84375, A1D5Q 1.65625。首选与后版的化学骨架一致。中下图青绿色显示原排名第 5 位、前五中距参照最近的姿态。按完整配体的对称等价重原子在地图坐标系内比较，RMSD 为 1.464 Å，低于 2 Å。前五中的这一项用了晚版坐标作回顾性挑选。选图只依据原始排名和 RMSD。Build 的位点来自这次全图搜索的预测区域中心，进入 Build 的身份为实际匹配结果 IMN。

## 服务器原件

本地镜像位于 `D:/AdaLigand_LigandFinding/server`，下接服务器原路径。原始结果中的实例键为 `8xxv-A-402-IMN`，Find 区域编号为 `0`。姿态读取原始多分子 SDF 中从零开始的第 11 条记录，模型排序第 5。

- `/storage/penghongen/LigandSeek/ligand_finding_v1/experiments/8xxv/strict/gt/attempts/487453-rBquo9zz/sites.json`
- `/storage/penghongen/LigandSeek/ligand_finding_v1/inputs/8xxv/sites.json`
- `/storage/penghongen/LigandSeek/ligand_finding_v1/inputs/8xxv/provenance.json`
- `/storage/penghongen/LigandSeek/ligand_finding_v1/experiments/8xxv/strict/gt/attempts/487453-rBquo9zz/predictions/find.json`
- `/storage/penghongen/LigandSeek/ligand_finding_v1/inputs/8xxv/experiment.map.gz`
- `/storage/penghongen/LigandSeek/ligand_finding_v1/inputs/8xxv/old.cif`
- `/storage/penghongen/LigandSeek/ligand_finding_v1/inputs/8xxv/reference.cif`
- `/storage/penghongen/LigandSeek/ligand_finding_v1/experiments/8xxv/strict/gt/attempts/487453-tvKy9qiX/prepared/receptor.cif`
- `/storage/penghongen/LigandSeek/ligand_finding_v1/experiments/8xxv/strict/gt/attempts/487453-tvKy9qiX/prepared/sim.npy`
- `/storage/penghongen/LigandSeek/ligand_finding_v1/experiments/8xxv/strict/gt/attempts/487453-rBquo9zz/predictions/find/blobs/F2_blobs.npz`
- `/storage/penghongen/LigandSeek/ligand_finding_v1/experiments/8xxv/strict/gt/attempts/487453-rBquo9zz/predictions/find/inputs/density/8xxv/exp.npz`
- `/storage/penghongen/LigandSeek/ligand_finding_v1/experiments/8xxv/strict/gt/attempts/487453-rBquo9zz/predictions/build/0/poses.sdf`
- `/storage/penghongen/LigandSeek/ligand_finding_v1/experiments/8xxv/strict/gt/attempts/487453-rBquo9zz/predictions/run.json`
- `/storage/penghongen/LigandSeek/ligand_finding_v1/experiments/8xxv/strict/gt/attempts/487453-rBquo9zz/predictions/match.json`
- `/storage/penghongen/LigandSeek/ligand_finding_v1/experiments/8xxv/strict/gt/attempts/487453-rBquo9zz/predictions/build/0/ranking.json`

## 已登记的服务器追溯报告

- `/storage/penghongen/LigandSeek/ligand_finding_v1/figures/8xxv/trace.md`
- `/storage/penghongen/LigandSeek/ligand_finding_v1/supplement_20261122/figures/history_panels/8xxv/trace.md`

## 模型、图面和实验记录

[逐图相机和本地输入](native.json)登记了模型编号、可见对象、视角、相机尺度和框选坐标。[页面声明](page.json)记录服务器证据和每幅最终会话。[早版存档](https://files-versioned.wwpdb.org/pdb_versioned/data/entries/xx/pdb_00008xxv/pdb_00008xxv_xyz_v1-0.cif.gz) · [后版存档](https://files-versioned.wwpdb.org/pdb_versioned/data/entries/xx/pdb_00008xxv/pdb_00008xxv_xyz_v2-0.cif.gz)

## 本地同文的实验说明

服务器上的原始说明在本地逐字节保存。[8XXV-补建吲哚美辛](<../../../../../追溯文档/source/Findings/8XXV/8XXV-补建吲哚美辛.md>) · [历史配体简图-8XXV](<../../../../../追溯文档/source/Findings/8XXV/历史配体简图-8XXV.md>)。
