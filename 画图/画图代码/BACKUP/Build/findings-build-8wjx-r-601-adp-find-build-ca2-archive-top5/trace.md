# 8WJX R601 图件来源

早版 8WJX v1.1 在这里建有 ADP R601。图中以8WJX v2.0 的 ADP R601 为参照。ADP 为腺苷二磷酸。本次使用CryoAtom2 重建受体。先搜索整张电镜图。与该实例配对的区域编号为 0，考察顺位第 1，区域与配体的双向覆盖分别为 70.1% 和 88.3%。后续步骤使用该预测区域的中心。Build 使用给定身份 ADP。下图绿色是模型原排名第 5 位的姿态。它与参照的重原子 RMSD 为 0.631 Å，早版为 2.032 Å，相对改善 1.401 Å。这一姿态低于 2 Å。在原排名前五中按参照 RMSD 选出这份姿态，选择使用了参考坐标。按全体沉积实例（2 份）折算，这个区域首次进入 100% 的检查预算。该区域通过了 Find 的默认前景阈值。这里用参考实例在已经冻结的 Find 输出中配对区域，再向 Build 提供配体身份；建模中心仍取自该预测区域。

## 科学数据

判定与原始排名记录为 `C:/Users/15919/Desktop/_codex_worktrees/LigandSeek-ligand-finding/Findings/cases/8wjx/results/find-build/ca2.json`。下列服务器科学追溯和证据文件均有 D 盘同路径镜像。

- `/storage/penghongen/LigandSeek/ligand_finding_v1/supplement_20261122/figures/history_panels/8wjx/trace.md`
- `/storage/penghongen/LigandSeek/ligand_finding_v1/experiments/8wjx/find-build/ca2/attempts/489825-mWo3pyr4/result.json`
- `/storage/penghongen/LigandSeek/ligand_finding_v1/experiments/8wjx/find-build/ca2/attempts/489825-mWo3pyr4/poses.json`
- `/storage/penghongen/LigandSeek/ligand_finding_v1/experiments/8wjx/find-build/ca2/attempts/489825-mWo3pyr4/predictions/build/0/poses.sdf`
- `/storage/penghongen/LigandSeek/ligand_finding_v1/inputs/8wjx/old.cif`
- `/storage/penghongen/LigandSeek/ligand_finding_v1/inputs/8wjx/reference.cif`
- `/storage/penghongen/LigandSeek/ligand_finding_v1/inputs/8wjx/experiment.map.gz`

## ChimeraX 原生重建

从空白 ChimeraX 会话打开 [sources.cxc](../findings-build-8wjx-r-601-adp-build-only-ca2-archive-top1/ChimeraX/sources.cxc) 读取早版与参照的全套坐标，再打开一个面板命令文件即可重建对应 PNG 和 CXS。通篇相机使用正投影，受体卡通透明度 55%。已给出每幅图的定位框坐标和源图像文件的绝对路径。

- [earlier.cxc](../findings-build-8wjx-r-601-adp-build-only-ca2-archive-top1/ChimeraX/earlier.cxc)  →  `C:/Users/15919/Desktop/论文草稿/画图/Chimera/BACKUP/Build/8wjx/r-601-adp-archive/earlier.cxs`
- [upper.cxc](../findings-build-8wjx-r-601-adp-build-only-ca2-archive-top1/ChimeraX/upper.cxc)  →  `C:/Users/15919/Desktop/论文草稿/画图/Chimera/BACKUP/Build/8wjx/r-601-adp-archive/upper.cxs`
- [lower.cxc](ChimeraX/lower.cxc)  →  `C:/Users/15919/Desktop/论文草稿/画图/Chimera/BACKUP/Build/8wjx/r-601-adp-archive/findings-build-8wjx-r-601-adp-find-build-ca2-archive-top5/lower.cxs`
- [later.cxc](../findings-build-8wjx-r-601-adp-build-only-ca2-archive-top1/ChimeraX/later.cxc)  →  `C:/Users/15919/Desktop/论文草稿/画图/Chimera/BACKUP/Build/8wjx/r-601-adp-archive/later.cxs`

含完整原图、受体与历史分析模型的病例初始会话为 `C:/Users/15919/Desktop/论文草稿/画图/Chimera/BACKUP/Build/8wjx/initial.cxs`。

原始文件 `/storage/penghongen/LigandSeek/ligand_finding_v1/experiments/8wjx/find-build/ca2/attempts/489825-mWo3pyr4/predictions/build/0/poses.sdf` 的 SHA-256 为 `54f41ce1a09abcadedd9fde7aba3bafabb5cd0371bef684c57bffab5613b6c62`。本页提取材料为 `selected.sdf`，SHA-256 为 `af189ad3ad03464d6213e5a100beaf5ffee95a1ccd249d0435dda15f01fb74e4`。选取多记录 SDF 中从零计数的第 11 条记录，这条记录在模型原排名第 5 位。

## 本地同文的实验说明

服务器上的原始说明在本地逐字节保存。[8WJX-历史配体简图](<../../../../../追溯文档/source/Findings/8WJX/8WJX-历史配体简图.md>)。
