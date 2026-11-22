# findings-find-6e1h-b-1502-clr-strict-gt-blob 数据追溯

6E1H v1.3 的早期公开坐标在此处缺少胆固醇（CLR），6RVD v1.2 在 B 链 1502 处列出这一份配体。LigandSeek 用从早版坐标取出的去配体受体搜索 EMD-8955 全图（3.5 Å）。与该实例配对的区域编号为 10，在全图排第 11，首次进入 100% 检查预算。区域中被参考实例覆盖的体素占 75.8%，参考实例中被区域覆盖的体素占 62.6%，两者均达到 30%。该区域低于 Find 默认前景阈值，在按排名扩查候选时找到。Match 在此预测区域比较候选并选出 CLR，各候选得分（由高到低）为 CLR 4.3125, PLM 4.09375, NAG 1.38281。首选与后版的化学骨架一致。中下图青绿色表面为这一预测区域的完整体素掩码，蓝色为后版沉积配体。该页展示模型找回的位置。

## 服务器原件

本地镜像位于 `D:/AdaLigand_LigandFinding/server`，下接服务器原路径。原始结果中的实例键为 `6e1h-B-1502-CLR`，Find 区域编号为 `10`。图中青绿色曲面由该区域的全部体素生成。

- `/storage/penghongen/LigandSeek/ligand_finding_v1/experiments/6e1h/strict/gt/attempts/487455-Z1RFebm8/sites.json`
- `/storage/penghongen/LigandSeek/ligand_finding_v1/inputs/6e1h/sites.json`
- `/storage/penghongen/LigandSeek/ligand_finding_v1/inputs/6e1h/provenance.json`
- `/storage/penghongen/LigandSeek/ligand_finding_v1/experiments/6e1h/strict/gt/attempts/487455-Z1RFebm8/predictions/find.json`
- `/storage/penghongen/LigandSeek/ligand_finding_v1/inputs/6e1h/experiment.map.gz`
- `/storage/penghongen/LigandSeek/ligand_finding_v1/inputs/6e1h/old.cif`
- `/storage/penghongen/LigandSeek/ligand_finding_v1/inputs/6e1h/reference.cif`
- `/storage/penghongen/LigandSeek/ligand_finding_v1/experiments/6e1h/strict/gt/attempts/487455-Z1RFebm8/prepared/receptor.cif`
- `/storage/penghongen/LigandSeek/ligand_finding_v1/experiments/6e1h/strict/gt/attempts/487455-Z1RFebm8/prepared/sim.npy`
- `/storage/penghongen/LigandSeek/ligand_finding_v1/experiments/6e1h/strict/gt/attempts/487455-Z1RFebm8/predictions/find/blobs/F2_blobs.npz`
- `/storage/penghongen/LigandSeek/ligand_finding_v1/experiments/6e1h/strict/gt/attempts/487455-Z1RFebm8/predictions/find/inputs/density/6e1h/exp.npz`
- `/storage/penghongen/LigandSeek/ligand_finding_v1/experiments/6e1h/strict/gt/attempts/487455-Z1RFebm8/predictions/run.json`
- `/storage/penghongen/LigandSeek/ligand_finding_v1/experiments/6e1h/strict/gt/attempts/487455-Z1RFebm8/predictions/match.json`

## 已登记的服务器追溯报告

- `/storage/penghongen/LigandSeek/ligand_finding_v1/figures/6e1h/trace.md`
- `/storage/penghongen/LigandSeek/ligand_finding_v1/supplement_20261122/figures/history_panels/6e1h/trace.md`

## 模型、图面和实验记录

[逐图相机和本地输入](native.json)登记了模型编号、可见对象、视角、相机尺度和框选坐标。[页面声明](page.json)记录服务器证据和每幅最终会话。[早版存档](https://files-versioned.wwpdb.org/pdb_versioned/data/entries/e1/pdb_00006e1h/pdb_00006e1h_xyz_v1-3.cif.gz) · [后版存档](https://files-versioned.wwpdb.org/pdb_versioned/data/entries/rv/pdb_00006rvd/pdb_00006rvd_xyz_v1-2.cif.gz)

## 本地同文的实验说明

服务器上的原始说明在本地逐字节保存。[6E1H-游离与共价胆固醇](<../../../../../追溯文档/source/Findings/6E1H/6E1H-游离与共价胆固醇.md>) · [历史配体简图-6E1H](<../../../../../追溯文档/source/Findings/6E1H/历史配体简图-6E1H.md>)。
