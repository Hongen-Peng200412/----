# 9LK8 A701 图件来源

早版 9LK8 v1.1 在这里建有 ABU A701。图中以9LK8 v2.0 的 ABU A701 为参照。ABU 为γ-氨基丁酸。本次使用CryoAtom2 重建受体。先搜索整张电镜图。与该实例配对的区域编号为 0，考察顺位第 1，区域与配体的双向覆盖分别为 64.0% 和 88.0%。后续步骤使用该预测区域的中心。Build 使用给定身份 ABU。下图绿色是模型原排名第 3 位的姿态。它与参照的重原子 RMSD 为 1.271 Å，早版为 2.071 Å，相对改善 0.800 Å。这一姿态低于 2 Å。在原排名前五中按参照 RMSD 选出这份姿态，选择使用了参考坐标。按全体沉积实例（2 份）折算，这个区域首次进入 100% 的检查预算。该区域低于 Find 的默认前景阈值，按原始排序扩查时命中。这里用参考实例在已经冻结的 Find 输出中配对区域，再向 Build 提供配体身份；建模中心仍取自该预测区域。

## 科学数据

判定与原始排名记录为 `C:/Users/15919/Desktop/_codex_worktrees/LigandSeek-ligand-finding/Findings/cases/9lk8/results/find-build/ca2.json`。下列服务器科学追溯和证据文件均有 D 盘同路径镜像。

- `/storage/penghongen/LigandSeek/ligand_finding_v1/supplement_20261122/figures/history_panels/9lk8/trace.md`
- `/storage/penghongen/LigandSeek/ligand_finding_v1/experiments/9lk8/find-build/ca2/result.json`
- `/storage/penghongen/LigandSeek/ligand_finding_v1/supplement_20261122/9lk8/find-build/ca2/attempts/487453-first/poses.json`
- `/storage/penghongen/LigandSeek/ligand_finding_v1/supplement_20261122/9lk8/find-build/ca2/attempts/487453-first/predictions/build/0/poses.sdf`
- `/storage/penghongen/LigandSeek/ligand_finding_v1/inputs/9lk8/old.cif`
- `/storage/penghongen/LigandSeek/ligand_finding_v1/inputs/9lk8/reference.cif`
- `/storage/penghongen/LigandSeek/ligand_finding_v1/inputs/9lk8/experiment.map.gz`

## ChimeraX 原生重建

从空白 ChimeraX 会话打开 [sources.cxc](../findings-build-9lk8-a-701-abu-build-only-gt-archive-top1/ChimeraX/sources.cxc) 读取早版与参照的全套坐标，再打开一个面板命令文件即可重建对应 PNG 和 CXS。通篇相机使用正投影，受体卡通透明度 55%。已给出每幅图的定位框坐标和源图像文件的绝对路径。

- [earlier.cxc](../findings-build-9lk8-a-701-abu-build-only-gt-archive-top1/ChimeraX/earlier.cxc)  →  `C:/Users/15919/Desktop/论文草稿/画图/Chimera/BACKUP/Build/9lk8/a-701-abu-archive/earlier.cxs`
- [upper.cxc](../findings-build-9lk8-a-701-abu-build-only-gt-archive-top1/ChimeraX/upper.cxc)  →  `C:/Users/15919/Desktop/论文草稿/画图/Chimera/BACKUP/Build/9lk8/a-701-abu-archive/upper.cxs`
- [lower.cxc](ChimeraX/lower.cxc)  →  `C:/Users/15919/Desktop/论文草稿/画图/Chimera/BACKUP/Build/9lk8/a-701-abu-archive/findings-build-9lk8-a-701-abu-find-build-ca2-archive-top5/lower.cxs`
- [later.cxc](../findings-build-9lk8-a-701-abu-build-only-gt-archive-top1/ChimeraX/later.cxc)  →  `C:/Users/15919/Desktop/论文草稿/画图/Chimera/BACKUP/Build/9lk8/a-701-abu-archive/later.cxs`

含完整原图、受体与历史分析模型的病例初始会话为 `C:/Users/15919/Desktop/论文草稿/画图/Chimera/BACKUP/Build/9lk8/initial.cxs`。

原始文件 `/storage/penghongen/LigandSeek/ligand_finding_v1/supplement_20261122/9lk8/find-build/ca2/attempts/487453-first/predictions/build/0/poses.sdf` 的 SHA-256 为 `992e4e5968140848419c4cd5cd9df1a106812a8e9fa38acd32f0b9e26aa8a2b2`。本页提取材料为 `selected.sdf`，SHA-256 为 `ac89e6ac3e4ef5fc9a0a4bfcad779feda795757e41f1ad42c4abd49d19b9da0b`。选取多记录 SDF 中从零计数的第 20 条记录，这条记录在模型原排名第 3 位。

## 本地同文的实验说明

服务器上的原始说明在本地逐字节保存。[9LK8-历史配体简图](<../../../../../追溯文档/source/Findings/9LK8/9LK8-历史配体简图.md>)。
