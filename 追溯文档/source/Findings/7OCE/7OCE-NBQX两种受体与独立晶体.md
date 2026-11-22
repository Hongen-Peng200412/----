# 7OCE · NBQX 两种整图受体与两份晶体

本图使用服务器 `/storage/penghongen/LigandSeek/ligand_finding_v1` 中公开沉积、原图以及严格运行原件。本地镜像为 `D:/AdaLigand_LigandFinding/server` 后接原服务器绝对路径。原件逐项列出路径、字节数与 SHA-256。[逐件来源](<C:/Users/15919/Desktop/论文草稿/画图/画图代码/BACKUP/7OCE/ca2/source_reads.json>)

## 位点与来源

稳定图名为 `@@backup-7oce-nbqx-crystal`。配体为 E2Q A901；全分子共有 23 个可比重原子。#1 为完整实验主图，#2 为完整沉积，#3 与 #4 为这两个正式运行中实际使用的 GT 与 CA2 受体。#5 为另一个研究的独立晶体 6FQH，所示配体来自 A301，按口袋内 62 对 Cα 叠合，RMSD 0.463 Å。另一晶体拷贝逐姿态核查。全部图沿用完整原图推荐等值 0.026。

- strict_gt 的科学源目录为 `/storage/penghongen/LigandSeek/ligand_finding_v1/experiments/7oce/strict/gt/attempts/487453-oSHjd7AD/predictions`。Find 区域 0 排 1/26。完整二值体素从 `find/blobs/F2_blobs.npz` 取出，角点原点与步长来自 `find/inputs/density/7oce/exp.npz`，显示时换算为体素中心。SDF 按正式排名从 `build/0/poses.sdf` 抽取并按已有化学成分字典和图连接校对原子。
- strict_ca2 的科学源目录为 `/storage/penghongen/LigandSeek/ligand_finding_v1/experiments/7oce/strict/ca2/attempts/487453-Ipwd7n0P/predictions`。Find 区域 1 排 2/27。完整二值体素从 `find/blobs/F2_blobs.npz` 取出，角点原点与步长来自 `find/inputs/density/7oce/exp.npz`，显示时换算为体素中心。SDF 按正式排名从 `build/1/poses.sdf` 抽取并按已有化学成分字典和图连接校对原子。

## 科学读法

原沉积至主晶体 6.696 Å，GT 首选 3.293 Å，GT 第 2 名 1.021 Å。CA2 首选 0.919 Å，第 3 名 0.659 Å，换另一份晶体则为 1.134 和 0.981 Å。两枚羰基氧在 CA2 的第 1、3 名均进入原图推荐等值面，硝基均仅 1/3。比较对象的羰基氧用红球、硫用金球。三对跨受体未归属区域主要覆盖多份已建 PC1。此版补入首选修正的 CA2 结果，第 34 页早期 GT 版的图件及发布收据完整保存在原目录。[原版发布收据](<C:/Users/15919/Desktop/论文草稿/画图/画图代码/BACKUP/7OCE/publication.json>)。

[全部十个预测、受体与密度证据](<C:/Users/15919/Desktop/_codex_worktrees/LigandSeek-ligand-finding/Findings/cases/7oce/NBQX两种受体与未归属区域.md>) · [文章来源与对照](https://pmc.ncbi.nlm.nih.gov/articles/PMC9976687/#Fig3) · [可重开的原生会话和命令](<C:/Users/15919/Desktop/论文草稿/画图/画图代码/BACKUP/7OCE/ca2/README.md>)
