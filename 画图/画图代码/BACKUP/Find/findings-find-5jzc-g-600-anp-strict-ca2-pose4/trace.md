# findings-find-5jzc-g-600-anp-strict-ca2-pose4 数据追溯

5JZC v1.2 的早期公开坐标在此处缺少ATP 类似物 ANP（ANP），5NP7 v1.5 在 G 链 600 处列出这一份配体。LigandSeek 用由 CryoAtom2 从早版序列建出的受体搜索 EMD-8183 全图（4.2 Å）。与该实例配对的区域编号为 9，在全图排第 10，首次进入 200% 检查预算。区域中被参考实例覆盖的体素占 62.4%，参考实例中被区域覆盖的体素占 81.9%，两者均达到 30%。该区域通过 Find 的默认前景阈值。匹配集合只包含 ANP，身份由这个单候选集合限定。中下图青绿色显示原排名第 4 位、前五中距参照最近的姿态。按完整配体的对称等价重原子在地图坐标系内比较，RMSD 为 1.607 Å，低于 2 Å。前五中的这一项用了晚版坐标作回顾性挑选。选图只依据原始排名和 RMSD。Build 的位点来自这次全图搜索的预测区域中心，进入 Build 的身份为实际匹配结果 ANP。在 4 个核糖碳手性中心中，有 1 个与晚版参照相反（C3'）。核糖构型的比较单列糖环的碳中心；磷酸端氧交换引起的 CIP 标记变化另见逐原子记录。

## 服务器原件

本地镜像位于 `D:/AdaLigand_LigandFinding/server`，下接服务器原路径。原始结果中的实例键为 `5jzc-G-600-ANP`，Find 区域编号为 `9`。姿态读取原始多分子 SDF 中从零开始的第 5 条记录，模型排序第 4。

- `/storage/penghongen/LigandSeek/ligand_finding_v1/experiments/5jzc/strict/ca2/attempts/487455-2nDcocFO/sites.json`
- `/storage/penghongen/LigandSeek/ligand_finding_v1/inputs/5jzc/sites.json`
- `/storage/penghongen/LigandSeek/ligand_finding_v1/inputs/5jzc/provenance.json`
- `/storage/penghongen/LigandSeek/ligand_finding_v1/experiments/5jzc/strict/ca2/attempts/487455-2nDcocFO/predictions/find.json`
- `/storage/penghongen/LigandSeek/ligand_finding_v1/inputs/5jzc/experiment.map.gz`
- `/storage/penghongen/LigandSeek/ligand_finding_v1/inputs/5jzc/old.cif`
- `/storage/penghongen/LigandSeek/ligand_finding_v1/inputs/5jzc/reference.cif`
- `/storage/penghongen/LigandSeek/ligand_finding_v1/experiments/5jzc/strict/ca2/attempts/487455-2nDcocFO/prepared/receptor.cif`
- `/storage/penghongen/LigandSeek/ligand_finding_v1/experiments/5jzc/strict/ca2/attempts/487455-2nDcocFO/prepared/sim.npy`
- `/storage/penghongen/LigandSeek/ligand_finding_v1/experiments/5jzc/strict/ca2/attempts/487455-2nDcocFO/predictions/find/blobs/F2_blobs.npz`
- `/storage/penghongen/LigandSeek/ligand_finding_v1/experiments/5jzc/strict/ca2/attempts/487455-2nDcocFO/predictions/find/inputs/density/5jzc/exp.npz`
- `/storage/penghongen/LigandSeek/ligand_finding_v1/experiments/5jzc/strict/ca2/attempts/487455-2nDcocFO/predictions/build/9/poses.sdf`
- `/storage/penghongen/LigandSeek/ligand_finding_v1/experiments/5jzc/strict/ca2/attempts/487455-2nDcocFO/predictions/run.json`
- `/storage/penghongen/LigandSeek/ligand_finding_v1/experiments/5jzc/strict/ca2/attempts/487455-2nDcocFO/predictions/match.json`
- `/storage/penghongen/LigandSeek/ligand_finding_v1/experiments/5jzc/strict/ca2/attempts/487455-2nDcocFO/predictions/build/9/ranking.json`

## 已登记的服务器追溯报告

- `/storage/penghongen/LigandSeek/ligand_finding_v1/figures/5jzc/trace.md`
- `/storage/penghongen/LigandSeek/ligand_finding_v1/supplement_20261122/figures/history_panels/5jzc/trace.md`

## 模型、图面和实验记录

[逐图相机和本地输入](native.json)登记了模型编号、可见对象、视角、相机尺度和框选坐标。[页面声明](page.json)记录服务器证据和每幅最终会话。[早版存档](https://files-versioned.wwpdb.org/pdb_versioned/data/entries/jz/pdb_00005jzc/pdb_00005jzc_xyz_v1-2.cif.gz) · [后版存档](https://files-versioned.wwpdb.org/pdb_versioned/data/entries/np/pdb_00005np7/pdb_00005np7_xyz_v1-5.cif.gz)

## 本地同文的实验说明

服务器上的原始说明在本地逐字节保存。[5JZC-七拷贝ANP与F600受体占位](<../../../../../追溯文档/source/Findings/5JZC/5JZC-七拷贝ANP与F600受体占位.md>) · [历史配体简图-5JZC](<../../../../../追溯文档/source/Findings/5JZC/历史配体简图-5JZC.md>)。
