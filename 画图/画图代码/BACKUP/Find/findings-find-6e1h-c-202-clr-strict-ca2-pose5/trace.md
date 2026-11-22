# findings-find-6e1h-c-202-clr-strict-ca2-pose5 数据追溯

6E1H v1.3 的早期公开坐标在此处缺少胆固醇（CLR），6RVD v1.2 在 C 链 202 处列出这一份配体。LigandSeek 用由 CryoAtom2 从早版序列建出的受体搜索 EMD-8955 全图（3.5 Å）。与该实例配对的区域编号为 1，在全图排第 2，首次进入 100% 检查预算。区域中被参考实例覆盖的体素占 77.0%，参考实例中被区域覆盖的体素占 75.6%，两者均达到 30%。该区域通过 Find 的默认前景阈值。Match 在此预测区域比较候选并选出 CLR，各候选得分（由高到低）为 CLR 5.625, PLM 4.125, NAG 1.5625。首选与后版的化学骨架一致。中下图青绿色显示原排名第 5 位、前五中距参照最近的姿态。按完整配体的对称等价重原子在地图坐标系内比较，RMSD 为 1.300 Å，低于 2 Å。前五中的这一项用了晚版坐标作回顾性挑选。选图只依据原始排名和 RMSD。6RVD 将此胆固醇与 Shh-N 共价相接。该实例在原评估中单列于常规游离配体姿态分母之外；本页的坐标比较仅涉及胆固醇片段，共价键形成未作评估。Build 的位点来自这次全图搜索的预测区域中心，进入 Build 的身份为实际匹配结果 CLR。在 8 个手性中心中，有 5 个与晚版参照相反（C3, C8, C9, C10, C14）。

## 服务器原件

本地镜像位于 `D:/AdaLigand_LigandFinding/server`，下接服务器原路径。原始结果中的实例键为 `6e1h-C-202-CLR`，Find 区域编号为 `1`。姿态读取原始多分子 SDF 中从零开始的第 35 条记录，模型排序第 5。

- `/storage/penghongen/LigandSeek/ligand_finding_v1/experiments/6e1h/strict/ca2/attempts/487455-Av2mrOIK/sites.json`
- `/storage/penghongen/LigandSeek/ligand_finding_v1/inputs/6e1h/sites.json`
- `/storage/penghongen/LigandSeek/ligand_finding_v1/inputs/6e1h/provenance.json`
- `/storage/penghongen/LigandSeek/ligand_finding_v1/experiments/6e1h/strict/ca2/attempts/487455-Av2mrOIK/predictions/find.json`
- `/storage/penghongen/LigandSeek/ligand_finding_v1/inputs/6e1h/experiment.map.gz`
- `/storage/penghongen/LigandSeek/ligand_finding_v1/inputs/6e1h/old.cif`
- `/storage/penghongen/LigandSeek/ligand_finding_v1/inputs/6e1h/reference.cif`
- `/storage/penghongen/LigandSeek/ligand_finding_v1/experiments/6e1h/strict/ca2/attempts/487455-Av2mrOIK/prepared/receptor.cif`
- `/storage/penghongen/LigandSeek/ligand_finding_v1/experiments/6e1h/strict/ca2/attempts/487455-Av2mrOIK/prepared/sim.npy`
- `/storage/penghongen/LigandSeek/ligand_finding_v1/experiments/6e1h/strict/ca2/attempts/487455-Av2mrOIK/predictions/find/blobs/F2_blobs.npz`
- `/storage/penghongen/LigandSeek/ligand_finding_v1/experiments/6e1h/strict/ca2/attempts/487455-Av2mrOIK/predictions/find/inputs/density/6e1h/exp.npz`
- `/storage/penghongen/LigandSeek/ligand_finding_v1/experiments/6e1h/strict/ca2/attempts/487455-Av2mrOIK/predictions/build/1/poses.sdf`
- `/storage/penghongen/LigandSeek/ligand_finding_v1/experiments/6e1h/strict/ca2/attempts/487455-Av2mrOIK/predictions/run.json`
- `/storage/penghongen/LigandSeek/ligand_finding_v1/experiments/6e1h/strict/ca2/attempts/487455-Av2mrOIK/predictions/match.json`
- `/storage/penghongen/LigandSeek/ligand_finding_v1/experiments/6e1h/strict/ca2/attempts/487455-Av2mrOIK/predictions/build/1/ranking.json`

## 已登记的服务器追溯报告

- `/storage/penghongen/LigandSeek/ligand_finding_v1/figures/6e1h/trace.md`
- `/storage/penghongen/LigandSeek/ligand_finding_v1/supplement_20261122/figures/history_panels/6e1h/trace.md`

## 模型、图面和实验记录

[逐图相机和本地输入](native.json)登记了模型编号、可见对象、视角、相机尺度和框选坐标。[页面声明](page.json)记录服务器证据和每幅最终会话。[早版存档](https://files-versioned.wwpdb.org/pdb_versioned/data/entries/e1/pdb_00006e1h/pdb_00006e1h_xyz_v1-3.cif.gz) · [后版存档](https://files-versioned.wwpdb.org/pdb_versioned/data/entries/rv/pdb_00006rvd/pdb_00006rvd_xyz_v1-2.cif.gz)

## 本地同文的实验说明

服务器上的原始说明在本地逐字节保存。[6E1H-游离与共价胆固醇](<../../../../../追溯文档/source/Findings/6E1H/6E1H-游离与共价胆固醇.md>) · [历史配体简图-6E1H](<../../../../../追溯文档/source/Findings/6E1H/历史配体简图-6E1H.md>)。
