# 9LK8 A701 图件来源

早版 9LK8 v1.1 在这里建有 ABU A701。图中以9LK8 v2.0 的 ABU A701 为参照。ABU 为γ-氨基丁酸。本次使用CryoAtom2 重建受体。先搜索整张电镜图。与该实例配对的区域编号为 0，考察顺位第 1，区域与配体的双向覆盖分别为 64.0% 和 88.0%。后续步骤使用该预测区域的中心。Build 使用给定身份 ABU。下图绿色是模型原排名第 3 位的姿态。它与参照的重原子 RMSD 为 1.313 Å，早版为 2.071 Å，相对改善 0.758 Å。这一姿态低于 2 Å。在原排名前五中按参照 RMSD 选出这份姿态，选择使用了参考坐标。该区域未越过 Find 的默认前景阈值，依原始区域排名纳入评估。按全体沉积实例（2 份）折算，这个区域首次进入 100% 的检查预算。该次严格实验只有一个候选身份，程序将它交给 Build，在预测区域中心自动建模。定位和建模均已完成，才用参照实例核对区域与姿态。

## 科学数据

判定与原始排名记录为 `C:/Users/15919/Desktop/_codex_worktrees/LigandSeek-ligand-finding/Findings/cases/9lk8/results/strict/ca2.json`。下列服务器科学追溯和证据文件均有 D 盘同路径镜像。

- `/storage/penghongen/LigandSeek/ligand_finding_v1/supplement_20261122/figures/history_panels/9lk8/trace.md`
- `/storage/penghongen/LigandSeek/ligand_finding_v1/experiments/9lk8/strict/ca2/attempts/487455-CIfYb3EZ/sites.json`
- `/storage/penghongen/LigandSeek/ligand_finding_v1/experiments/9lk8/strict/ca2/attempts/487455-CIfYb3EZ/predictions/build/0/poses.sdf`
- `/storage/penghongen/LigandSeek/ligand_finding_v1/inputs/9lk8/old.cif`
- `/storage/penghongen/LigandSeek/ligand_finding_v1/inputs/9lk8/reference.cif`
- `/storage/penghongen/LigandSeek/ligand_finding_v1/inputs/9lk8/experiment.map.gz`

## ChimeraX 原生重建

从空白 ChimeraX 会话打开 [sources.cxc](../findings-build-9lk8-a-701-abu-build-only-gt-archive-top1/ChimeraX/sources.cxc) 读取早版与参照的全套坐标，再打开一个面板命令文件即可重建对应 PNG 和 CXS。通篇相机使用正投影，受体卡通透明度 55%。已给出每幅图的定位框坐标和源图像文件的绝对路径。

- [earlier.cxc](../findings-build-9lk8-a-701-abu-build-only-gt-archive-top1/ChimeraX/earlier.cxc)  →  `C:/Users/15919/Desktop/论文草稿/画图/Chimera/BACKUP/Build/9lk8/a-701-abu-archive/earlier.cxs`
- [upper.cxc](../findings-build-9lk8-a-701-abu-build-only-gt-archive-top1/ChimeraX/upper.cxc)  →  `C:/Users/15919/Desktop/论文草稿/画图/Chimera/BACKUP/Build/9lk8/a-701-abu-archive/upper.cxs`
- [lower.cxc](ChimeraX/lower.cxc)  →  `C:/Users/15919/Desktop/论文草稿/画图/Chimera/BACKUP/Build/9lk8/a-701-abu-archive/findings-build-9lk8-a-701-abu-strict-ca2-archive-top5/lower.cxs`
- [later.cxc](../findings-build-9lk8-a-701-abu-build-only-gt-archive-top1/ChimeraX/later.cxc)  →  `C:/Users/15919/Desktop/论文草稿/画图/Chimera/BACKUP/Build/9lk8/a-701-abu-archive/later.cxs`

含完整原图、受体与历史分析模型的病例初始会话为 `C:/Users/15919/Desktop/论文草稿/画图/Chimera/BACKUP/Build/9lk8/initial.cxs`。

原始文件 `/storage/penghongen/LigandSeek/ligand_finding_v1/experiments/9lk8/strict/ca2/attempts/487455-CIfYb3EZ/predictions/build/0/poses.sdf` 的 SHA-256 为 `1a58bd1e125af7c0bab2001636a011e59738f601005a988beac475926f798ea7`。本页提取材料为 `selected.sdf`，SHA-256 为 `17236efd6396fc24edc8ec31ad4011e12dc53df437b1ea7a689e85e61b044a1d`。选取多记录 SDF 中从零计数的第 20 条记录，这条记录在模型原排名第 3 位。

## 本地同文的实验说明

服务器上的原始说明在本地逐字节保存。[9LK8-历史配体简图](<../../../../../追溯文档/source/Findings/9LK8/9LK8-历史配体简图.md>)。
