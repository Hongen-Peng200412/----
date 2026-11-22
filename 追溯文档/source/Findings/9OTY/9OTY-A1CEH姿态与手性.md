# 9OTY 的来源、分母与选择

图中 A1CEH B502、实验图、两套受体和模型姿态均取自服务器的同一份病例登记。GT 输入来自去配体的 9OTY v1.1，CA2 输入由其蛋白质序列构建。完整 v1.1、v2.2 用于坐标对照。模型从 EMD-70862 全图定位。2026-01-01 归档与现行主图解压后 SHA-256 相同。主图摘要可从 `scientific_receipt.json → map.map_sha256` 核实，逐个服务器文件的绝对路径、字节数、SHA-256 与本地 D 盘精确副本见[原件清单](source_reads.json)。

全图预算分母为 3 个参考实例；可评估集合有 2 个。GT 的区域编号 1 全图排名第 2，同时满足预测覆盖与参考覆盖 ≥ 0.30。这是唯一与 B502 合格配对的区域。该区域把 A1CEH 的非手性骨架排在 A1CEG 之前。严格 CA2 没有合格区域。两份运行的原始逐实例报告、坐标与候选都列在清单中，不使用 CA2 预测填补 GT 对照。

姿态全部取自 GT `predictions/build/1/poses.sdf`。在同目录 `ranking.json` 中按 `self_ranking` 递减、`sample_index` 递增排序，依照 `candidates.json`、`evaluation/build.json`、`sites.json` 的样本号、SDF 下标和模型名次交叉核对。图中两种预测来自样本 3（首选）和 31（前五最近，模型第 5 名）。选第 5 名使用了 v2.2 参考。实际给出其余名次和全部 50 份姿态的手性，避免只报告距离最小的一个。

RMSD 使用世界坐标中的 27 个可见重原子。CCD 键图有两套对称对应，其中一套交换单取代苯环的邻位与间位，采用全分子 RMSD 较小的对应。原子分为苯甲酰胺、异吲哚啉酮、戊二酰亚胺三个互不重叠的集合，保留整分子所选对应。三维手性由 CCD 的带键级拓扑结合每个实际 SDF 坐标以 RDKit 重建；CIP 构型针对 C17 单列。体素密度采用无平移、无旋转的原图，三线性插值至原子位置。采用沉积作者等密度 0.0346。[沉积方元数据](https://pdbj.org/emnavi/quick.php?id=emdb-70862)

在严格 GT 条件下，旧 R 型比参考偏离 2.675 Å，首选 S 型偏离 2.657 Å，抑制手性区分后的几何改善很小。模型第 5 名的几何偏差降至 2.274 Å，C17 仍为 S。50 个姿态中有 12 个为 R，最近者的偏差是 9.389 Å。模型找到了匹配该非手性骨架的区域，给出了更接近新版的局部构象。完整 R 型配体的纠正缺少支持。[分组、坐标与全部名次](scientific_receipt.json)

来源根为 `/storage/penghongen/LigandSeek/ligand_finding_v1/`。原始输入在 `inputs/9oty/`，GT 的固定结果在 `experiments/9oty/strict/gt/attempts/487455-mObG4WAi/`，CA2 在 `experiments/9oty/strict/ca2/attempts/487455-3eaewSdS/`。本地精确副本在 `D:/AdaLigand_LigandFinding/server/` 后接相同服务器路径。派生的单构象与 Find 掩码均由初始会话内嵌保存。论文子图以 ChimeraX 原生 PNG 为显示原件。[逐图教程](README.md)

## 后续 v3.0 修订

第 15 页以 2026 年 3 月 25 日的 v2.2 为比较参考。2026 年 11 月 18 日发布的 v3.0 在同一物理位点改用 S 型 A1CEK，编号为作者链 D 的残基 1。v2.2 中该位点为 R 型 A1CEH B502。两版该配体均有 27 个可见重原子，原图坐标系下质心相距 0.889 Å。本页的距离和 C17 对错均相对于 v2.2；同一首选预测的 C17 为 S，另按 v3.0 参考复算的重原子 RMSD 为 0.679 Å，见 [BACKUP 第 21 页的独立比较](C:/Users/15919/Desktop/论文草稿/画图/画图代码/BACKUP/9OTY-v3/README.md)。 [v2.2 坐标](https://files-versioned.wwpdb.org/pdb_versioned/data/entries/ot/pdb_00009oty/pdb_00009oty_xyz_v2-2.cif.gz) · [v3.0 坐标](https://files-versioned.wwpdb.org/pdb_versioned/data/entries/ot/pdb_00009oty/pdb_00009oty_xyz_v3-0.cif.gz)

两份压缩坐标的 SHA-256 依次为 `cf36e6def1a3b9fcf3adf23143ccb524698eee74e3c20eca836fb970d1ab6ac9` 和 `eccfa99ee4bf4625b42185eb7fb50a8c25b593a6ae348cae2ff1043d93347284`。以相同的 N16、C18、C23 顺序，分别减去各版 C17 坐标，再取三列坐标向量的行列式，v2.2 为 +2.568 Å³，v3.0 为 −2.617 Å³。两个 CCD 的名称分别标注 (3R) 与 (3S)。[A1CEH](https://www.rcsb.org/ligand/A1CEH) · [A1CEK](https://www.rcsb.org/ligand/A1CEK)
