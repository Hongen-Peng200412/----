# findings-find-8pqv-a-4703-anp-strict-ca2-blob 数据追溯

8PQV v1.1 的早期公开坐标在此处缺少ATP 类似物 ANP（ANP），8PQV v2.0 在 A 链 4703 处列出这一份配体。作者报告首次上传时已经建模这些核苷酸，此例展示公开坐标的遗漏。LigandSeek 用由 CryoAtom2 从早版序列建出的受体搜索 EMD-17825 全图（4 Å）。与该实例配对的区域编号为 1，在全图排第 2，首次进入 100% 检查预算。区域中被参考实例覆盖的体素占 67.3%，参考实例中被区域覆盖的体素占 89.6%，两者均达到 30%。该区域通过 Find 的默认前景阈值。Match 在此预测区域比较候选并选出 ATP，各候选得分（由高到低）为 ATP -2.0625, ANP -2.14062, ADP -3.82812。参照为 ANP。中下图青绿色表面为这一预测区域的完整体素掩码，蓝色为后版沉积配体。该页展示模型找回的位置。

## 服务器原件

本地镜像位于 `D:/AdaLigand_LigandFinding/server`，下接服务器原路径。原始结果中的实例键为 `8pqv-A-4703-ANP`，Find 区域编号为 `1`。图中青绿色曲面由该区域的全部体素生成。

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
- `/storage/penghongen/LigandSeek/ligand_finding_v1/experiments/8pqv/strict/ca2/attempts/489825-hnTbp1E5/predictions/run.json`
- `/storage/penghongen/LigandSeek/ligand_finding_v1/experiments/8pqv/strict/ca2/attempts/489825-hnTbp1E5/predictions/match.json`

## 已登记的服务器追溯报告

- `/storage/penghongen/LigandSeek/ligand_finding_v1/figures/8pqv/scientific_analysis/trace.md`
- `/storage/penghongen/LigandSeek/ligand_finding_v1/supplement_20261122/figures/history_panels/8pqv/trace.md`

## 模型、图面和实验记录

[逐图相机和本地输入](native.json)登记了模型编号、可见对象、视角、相机尺度和框选坐标。[页面声明](page.json)记录服务器证据和每幅最终会话。[早版存档](https://files-versioned.wwpdb.org/pdb_versioned/data/entries/pq/pdb_00008pqv/pdb_00008pqv_xyz_v1-1.cif.gz) · [后版存档](https://files-versioned.wwpdb.org/pdb_versioned/data/entries/pq/pdb_00008pqv/pdb_00008pqv_xyz_v2-0.cif.gz)

## 本地同文的实验说明

服务器上的原始说明在本地逐字节保存。[8PQV-公开条目遗失的四个核苷酸](<../../../../../追溯文档/source/Findings/8PQV/8PQV-公开条目遗失的四个核苷酸.md>) · [历史配体简图-8PQV](<../../../../../追溯文档/source/Findings/8PQV/历史配体简图-8PQV.md>)。
