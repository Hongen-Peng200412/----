# 7LEP · MPQX 两种整图受体与两份晶体

本图使用服务器 `/storage/penghongen/LigandSeek/ligand_finding_v1` 中公开沉积、原图以及严格运行原件。本地镜像为 `D:/AdaLigand_LigandFinding/server` 后接原服务器绝对路径。原件逐项列出路径、字节数与 SHA-256。[逐件来源](<C:/Users/15919/Desktop/论文草稿/画图/画图代码/BACKUP/7LEP/source_reads.json>)

## 位点与来源

稳定图名为 `@@backup-7lep-mpqx-crystal`。配体为 ZK1 A901；全分子共有 27 个可比重原子。#1 为完整实验主图，#2 为完整沉积，#3 与 #4 为这两个正式运行中实际使用的 GT 与 CA2 受体。#5 为另一个研究的独立晶体 5ZG2，所示配体来自 B901，按口袋内 63 对 Cα 叠合，RMSD 0.814 Å。另一晶体拷贝逐姿态核查。全部图沿用完整原图推荐等值 0.156。

- strict_gt 的科学源目录为 `/storage/penghongen/LigandSeek/ligand_finding_v1/experiments/7lep/strict/gt/attempts/487455-d5JJZGbh/predictions`。Find 区域 5 排 6/29。完整二值体素从 `find/blobs/F2_blobs.npz` 取出，角点原点与步长来自 `find/inputs/density/7lep/exp.npz`，显示时换算为体素中心。SDF 按正式排名从 `build/5/poses.sdf` 抽取并按已有化学成分字典和图连接校对原子。
- strict_ca2 的科学源目录为 `/storage/penghongen/LigandSeek/ligand_finding_v1/experiments/7lep/strict/ca2/attempts/487455-GRtUdPVu/predictions`。Find 区域 3 排 4/28。完整二值体素从 `find/blobs/F2_blobs.npz` 取出，角点原点与步长来自 `find/inputs/density/7lep/exp.npz`，显示时换算为体素中心。SDF 按正式排名从 `build/3/poses.sdf` 抽取并按已有化学成分字典和图连接校对原子。

## 科学读法

沉积距主晶体 1.318 Å。GT 首选及前五第 3 名为 0.998、0.727 Å，CA2 首选为 0.698 Å。膦酸甲基端是主要改善来源；相对独立晶体，这五个重原子的 RMSD 由 2.38 降至 CA2 的 0.66 Å，但主图过阈值原子数量由 4/5 降至 3/5。原实验是小鼠海马多亚型混合重建，链 A 含多个不同亚基；晶体是人 GluA2 配体结合域。两个未归属跨受体区域由多份 POV 磷脂及一份 D10 癸烷构成。

[全部十个预测、受体与密度证据](<C:/Users/15919/Desktop/_codex_worktrees/LigandSeek-ligand-finding/Findings/cases/7lep/MPQX与两份晶体及原图比较.md>) · [文章来源与对照](https://pmc.ncbi.nlm.nih.gov/articles/PMC9976687/#Fig3) · [可重开的原生会话和命令](<C:/Users/15919/Desktop/论文草稿/画图/画图代码/BACKUP/7LEP/README.md>)
