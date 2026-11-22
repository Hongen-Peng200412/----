# 7OCE · NBQX 在 Arg481 口袋中的姿态

稳定图名为 `@@backup-7oce-nbqx-crystal`。本页使用大鼠 AMPA 异源复合物 7OCE v1.3 的 A 链 NBQX A901（CCD E2Q，标签链 I）。独立参照为 1.76 Å 晶体 6FQH v1.3 的 GluA2 S729C 配体结合域二聚体，主参考 A301，另用 B301 核查拷贝选择。目标在电镜中位于 GluA1 亚基。每份晶体均用 12 Å 口袋内 62 对受体 Cα 配准，Cα RMSD 为 0.463 / 0.483 Å。比较保留 23 个重原子，仅考虑等价氧置换。[7OCE](https://www.rcsb.org/structure/7OCE) · [6FQH](https://www.rcsb.org/structure/6FQH)

## 原件与运行

实际原件均位于服务器 `/storage/penghongen/LigandSeek/ligand_finding_v1`，本地镜像为 `D:/AdaLigand_LigandFinding/server` 后接相同的绝对服务器路径。[每个文件的 SHA-256、大小和完整路径](<C:/Users/15919/Desktop/论文草稿/画图/画图代码/BACKUP/7OCE/source_reads.json>)

- #1 为 `inputs/7oce/experiment.map.gz`，来源 EMD-12805。它是两区域局部精修结果合成的实验主图，推荐等值为 0.026。全部面板均以相同原图、同一等值及同一聚焦范围显示，CXS 保存全图。#2 为 `inputs/7oce/old.cif`。
- #3 为实际严格运行 `experiments/7oce/strict/gt/attempts/487453-oSHjd7AD/prepared/receptor.cif`。该受体来自建模了配体的电镜结构，传入前移除配体。候选 CLR、E2Q、PC1 的 Match 分数分别为 −0.0352、5.75、−5.3125。
- #4 从 `figures/7oce/external/pdb_00006fqh_xyz_v1-3.cif.gz` 读取晶体 A301；使用 `inputs/7oce/external_reference.json` 中的已登记旋转与平移移入目标电镜坐标。#5 和 #6 分别保留 `predictions/build/0/poses.sdf` 的零基索引 26 和 2，与 `ranking.json`、`candidates.json` 及正式 Evaluate 的输出对应。两者是模型第 1、2 名。#7 使用 `predictions/find/blobs/F2_blobs.npz` 内区域 0 的所有体素，网格角点和步长由 `predictions/find/inputs/density/7oce/exp.npz` 给出，第一体素采样位置加半格。空间覆盖为区域 72.0% / 沉积实例 79.3%，26 个区域中排名第 1。
- 独立晶体、公共的 E2Q 化学字典与 EMDB 原始头文件均在 `figures/7oce/external/`。同目录留存 EMERALD 图 3b 同图重拟合的公开 PDB 成员，来自原论文的补充文件。它和晶体 A301 的固定坐标距离约 0.986 Å，只作公开对照。原论文报告此处局部分辨率约 2.75 Å。[EMD-12805](https://www.ebi.ac.uk/emdb/EMD-12805) · [EMERALD 图 3b](https://pmc.ncbi.nlm.nih.gov/articles/PMC9976687/#Fig3)

## 读图

原沉积、第 1 名、第 2 名距晶体 A301 为 6.696、3.293、1.021 Å，距 B301 为 6.733、3.204、0.885 Å。第 4 名也在两份晶体上低于 1.1 Å。由两个环羰基氧中点至磺酰胺硫的分子长轴相对主参考夹角分别为 175°、3°、9°。第 2 名的双羰基端均进入推荐等值面，两羰基氧分别距 Arg481 的 NH1/NH2 为 3.31/3.26 Å，硝基的三个原子中心均未达到相同等值。独立晶体可支持精细朝向，而当前电镜资料优先支持双羰基端。NBQX 无稳定四面体手性中心，本例考察空间方向和侧向位置。

原生图、可粘贴的 GUI 命令和逐条解释位于 `画图/Chimera/BACKUP/7OCE`；原子分组、密度、化学方向及接触距离见服务器 `figures/7oce/scientific_receipt.json`。[病例的前五与评价限制](<C:/Users/15919/Desktop/_codex_worktrees/LigandSeek-ligand-finding/Findings/cases/7oce/NBQX姿态翻转与晶体比较.md>) · [原生复现与核查](<C:/Users/15919/Desktop/论文草稿/画图/画图代码/BACKUP/7OCE/README.md>)
