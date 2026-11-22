# 9OTY B502 图件来源

早版 9OTY v1.1 在这里建有 A1CEH B502。图中以9OTY v2.2 的 A1CEH B502 为参照。本次使用早版人工受体。先搜索整张电镜图。与该实例配对的区域编号为 1，考察顺位第 2，区域与配体的双向覆盖分别为 59.4% 和 67.4%。后续步骤使用该预测区域的中心。Build 使用给定身份 A1CEH。下图绿色是模型原排名第 5 位的姿态。它与参照的重原子 RMSD 为 2.273 Å，早版为 2.675 Å，相对改善 0.402 Å。这一姿态位于 2 至 3 Å 之间。在原排名前五中按参照 RMSD 选出这份姿态，选择使用了参考坐标。按原始三维坐标核查，C17 在该姿态中为 S，参照为 R。按全体沉积实例（3 份）折算，这个区域首次进入 100% 的检查预算。该区域通过了 Find 的默认前景阈值。这里用参考实例在已经冻结的 Find 输出中配对区域，再向 Build 提供配体身份；建模中心仍取自该预测区域。

## 科学数据

判定与原始排名记录为 `C:/Users/15919/Desktop/_codex_worktrees/LigandSeek-ligand-finding/Findings/cases/9oty/results/find-build/gt.json`。下列服务器科学追溯和证据文件均有 D 盘同路径镜像。

- `/storage/penghongen/LigandSeek/ligand_finding_v1/supplement_20261122/figures/history_panels/9oty/trace.md`
- `/storage/penghongen/LigandSeek/ligand_finding_v1/experiments/9oty/find-build/gt/attempts/489825-EKJe1yO0/result.json`
- `/storage/penghongen/LigandSeek/ligand_finding_v1/experiments/9oty/find-build/gt/attempts/489825-EKJe1yO0/poses.json`
- `/storage/penghongen/LigandSeek/ligand_finding_v1/experiments/9oty/find-build/gt/attempts/489825-EKJe1yO0/predictions/build/1/poses.sdf`
- `/storage/penghongen/LigandSeek/ligand_finding_v1/inputs/9oty/old.cif`
- `/storage/penghongen/LigandSeek/ligand_finding_v1/inputs/9oty/reference.cif`
- `/storage/penghongen/LigandSeek/ligand_finding_v1/inputs/9oty/experiment.map.gz`

## ChimeraX 原生重建

从空白 ChimeraX 会话打开 [sources.cxc](../findings-build-9oty-b-502-a1ceh-build-only-ca2-archive-top1/ChimeraX/sources.cxc) 读取早版与参照的全套坐标，再打开一个面板命令文件即可重建对应 PNG 和 CXS。通篇相机使用正投影，受体卡通透明度 55%。已给出每幅图的定位框坐标和源图像文件的绝对路径。

- [earlier.cxc](../findings-build-9oty-b-502-a1ceh-build-only-ca2-archive-top1/ChimeraX/earlier.cxc)  →  `C:/Users/15919/Desktop/论文草稿/画图/Chimera/BACKUP/Build/9oty/b-502-a1ceh-archive/earlier.cxs`
- [upper.cxc](../findings-build-9oty-b-502-a1ceh-build-only-ca2-archive-top1/ChimeraX/upper.cxc)  →  `C:/Users/15919/Desktop/论文草稿/画图/Chimera/BACKUP/Build/9oty/b-502-a1ceh-archive/upper.cxs`
- [lower.cxc](ChimeraX/lower.cxc)  →  `C:/Users/15919/Desktop/论文草稿/画图/Chimera/BACKUP/Build/9oty/b-502-a1ceh-archive/findings-build-9oty-b-502-a1ceh-find-build-gt-archive-top5/lower.cxs`
- [later.cxc](../findings-build-9oty-b-502-a1ceh-build-only-ca2-archive-top1/ChimeraX/later.cxc)  →  `C:/Users/15919/Desktop/论文草稿/画图/Chimera/BACKUP/Build/9oty/b-502-a1ceh-archive/later.cxs`

含完整原图、受体与历史分析模型的病例初始会话为 `C:/Users/15919/Desktop/论文草稿/画图/Chimera/BACKUP/Build/9oty/initial.cxs`。

原始文件 `/storage/penghongen/LigandSeek/ligand_finding_v1/experiments/9oty/find-build/gt/attempts/489825-EKJe1yO0/predictions/build/1/poses.sdf` 的 SHA-256 为 `55c70af022d8d1846044f2967c93b5539bb1ac6f812d2f935308ba12c94e9258`。本页提取材料为 `selected.sdf`，SHA-256 为 `0b3e4bd91027e5174abf4d071d70085deacefb6aa42bed6d511c17b1fbc0fc13`。选取多记录 SDF 中从零计数的第 31 条记录，这条记录在模型原排名第 5 位。

## 本地同文的实验说明

服务器上的原始说明在本地逐字节保存。[9OTY-历史配体简图](<../../../../../追溯文档/source/Findings/9OTY/9OTY-历史配体简图.md>)。
