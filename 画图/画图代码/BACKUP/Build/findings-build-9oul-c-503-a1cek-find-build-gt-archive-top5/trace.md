# 9OUL C503 图件来源

早版 9OUL v1.3 在这里建有 A1CEK C503。图中以9OUL v2.0 的 A1CEK C503 为参照。本次使用早版人工受体。先搜索整张电镜图。与该实例配对的区域编号为 1，考察顺位第 2，区域与配体的双向覆盖分别为 48.0% 和 66.2%。后续步骤使用该预测区域的中心。Build 使用给定身份 A1CEK。下图绿色是模型原排名第 2 位的姿态。它与参照的重原子 RMSD 为 1.651 Å，早版为 2.656 Å，相对改善 1.005 Å。这一姿态低于 2 Å。在原排名前五中按参照 RMSD 选出这份姿态，选择使用了参考坐标。按原始三维坐标核查，C17 在该姿态中为 R，参照为 S。按全体沉积实例（3 份）折算，这个区域首次进入 100% 的检查预算。该区域通过了 Find 的默认前景阈值。这里用参考实例在已经冻结的 Find 输出中配对区域，再向 Build 提供配体身份；建模中心仍取自该预测区域。

## 科学数据

判定与原始排名记录为 `C:/Users/15919/Desktop/_codex_worktrees/LigandSeek-ligand-finding/Findings/cases/9oul/results/find-build/gt.json`。下列服务器科学追溯和证据文件均有 D 盘同路径镜像。

- `/storage/penghongen/LigandSeek/ligand_finding_v1/supplement_20261122/figures/history_panels/9oul/trace.md`
- `/storage/penghongen/LigandSeek/ligand_finding_v1/experiments/9oul/find-build/gt/attempts/487455-pzBjh2ZJ/result.json`
- `/storage/penghongen/LigandSeek/ligand_finding_v1/experiments/9oul/find-build/gt/attempts/487455-pzBjh2ZJ/poses.json`
- `/storage/penghongen/LigandSeek/ligand_finding_v1/experiments/9oul/find-build/gt/attempts/487455-pzBjh2ZJ/predictions/build/1/poses.sdf`
- `/storage/penghongen/LigandSeek/ligand_finding_v1/inputs/9oul/old.cif`
- `/storage/penghongen/LigandSeek/ligand_finding_v1/inputs/9oul/reference.cif`
- `/storage/penghongen/LigandSeek/ligand_finding_v1/inputs/9oul/experiment.map.gz`

## ChimeraX 原生重建

从空白 ChimeraX 会话打开 [sources.cxc](../findings-build-9oul-c-503-a1cek-build-only-gt-archive-top1/ChimeraX/sources.cxc) 读取早版与参照的全套坐标，再打开一个面板命令文件即可重建对应 PNG 和 CXS。通篇相机使用正投影，受体卡通透明度 55%。已给出每幅图的定位框坐标和源图像文件的绝对路径。

- [earlier.cxc](../findings-build-9oul-c-503-a1cek-build-only-gt-archive-top1/ChimeraX/earlier.cxc)  →  `C:/Users/15919/Desktop/论文草稿/画图/Chimera/BACKUP/Build/9oul/c-503-a1cek-archive/earlier.cxs`
- [upper.cxc](../findings-build-9oul-c-503-a1cek-build-only-gt-archive-top1/ChimeraX/upper.cxc)  →  `C:/Users/15919/Desktop/论文草稿/画图/Chimera/BACKUP/Build/9oul/c-503-a1cek-archive/upper.cxs`
- [lower.cxc](ChimeraX/lower.cxc)  →  `C:/Users/15919/Desktop/论文草稿/画图/Chimera/BACKUP/Build/9oul/c-503-a1cek-archive/findings-build-9oul-c-503-a1cek-find-build-gt-archive-top5/lower.cxs`
- [later.cxc](../findings-build-9oul-c-503-a1cek-build-only-gt-archive-top1/ChimeraX/later.cxc)  →  `C:/Users/15919/Desktop/论文草稿/画图/Chimera/BACKUP/Build/9oul/c-503-a1cek-archive/later.cxs`

含完整原图、受体与历史分析模型的病例初始会话为 `C:/Users/15919/Desktop/论文草稿/画图/Chimera/BACKUP/Build/9oul/initial.cxs`。

原始文件 `/storage/penghongen/LigandSeek/ligand_finding_v1/experiments/9oul/find-build/gt/attempts/487455-pzBjh2ZJ/predictions/build/1/poses.sdf` 的 SHA-256 为 `540e2401153b844f4f734a6c69e1d96598c69d386e57a939ea600ba86581fa1b`。本页提取材料为 `selected.sdf`，SHA-256 为 `a4a0e58586eb72943c94c62197660a10984dec9554d2916d1dc4c6909edd14e7`。选取多记录 SDF 中从零计数的第 34 条记录，这条记录在模型原排名第 2 位。

## 本地同文的实验说明

服务器上的原始说明在本地逐字节保存。[9OUL-历史配体简图](<../../../../../追溯文档/source/Findings/9OUL/9OUL-历史配体简图.md>)。
