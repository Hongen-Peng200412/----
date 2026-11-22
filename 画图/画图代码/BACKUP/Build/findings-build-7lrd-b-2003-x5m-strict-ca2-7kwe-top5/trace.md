# 7LRD B2003 图件来源

早版 7LRD v1.2 在这里建有 X5M B2003。图中以7KWE · 独立晶体 的 X5M B1101 为参照。本次使用CryoAtom2 重建受体。右侧为独立晶体结构。使用 76 对口袋受体 Cα 配准后，在固定地图坐标系内比较 22/22 个共有重原子。晶体和电镜实验的样品与构象条件可有差异。先搜索整张电镜图。与该实例配对的区域编号为 4，考察顺位第 5，区域与配体的双向覆盖分别为 73.5% 和 81.3%。后续步骤使用该预测区域的中心。Build 使用给定身份 X5M。下图绿色是模型原排名第 5 位的姿态。它与参照的重原子 RMSD 为 1.215 Å，早版为 1.517 Å，相对改善 0.302 Å。这一姿态低于 2 Å。在原排名前五中按参照 RMSD 选出这份姿态，选择使用了参考坐标。按原始三维坐标核查，C21 在该姿态中为 R，参照为 R。按全体沉积实例（8 份）折算，这个区域首次进入 100% 的检查预算。该区域通过了 Find 的默认前景阈值。该次严格实验只有一个候选身份，程序将它交给 Build，在预测区域中心自动建模。定位和建模均已完成，才用参照实例核对区域与姿态。

## 科学数据

判定与原始排名记录为 `C:/Users/15919/Desktop/_codex_worktrees/LigandSeek-ligand-finding/Findings/cases/7lrd/external_pose_comparison.json`。下列服务器科学追溯和证据文件均有 D 盘同路径镜像。

- `/storage/penghongen/LigandSeek/ligand_finding_v1/supplement_20261122/figures/history_panels/7lrd/trace.md`
- `/storage/penghongen/LigandSeek/ligand_finding_v1/experiments/7lrd/strict/ca2/attempts/487455-wJJDlxfs/sites.json`
- `/storage/penghongen/LigandSeek/ligand_finding_v1/experiments/7lrd/strict/ca2/attempts/487455-wJJDlxfs/evaluation/build.json`
- `/storage/penghongen/LigandSeek/ligand_finding_v1/experiments/7lrd/strict/ca2/attempts/487455-wJJDlxfs/predictions/build/4/poses.sdf`
- `/storage/penghongen/LigandSeek/ligand_finding_v1/inputs/7lrd/old.cif`
- `/storage/penghongen/LigandSeek/ligand_finding_v1/figures/7lrd/external/pdb_00007kwe_xyz_v1-2.cif.gz`
- `/storage/penghongen/LigandSeek/ligand_finding_v1/inputs/7lrd/experiment.map.gz`
- `/storage/penghongen/LigandSeek/ligand_finding_v1/inputs/7lrd/external_reference.json`

## ChimeraX 原生重建

从空白 ChimeraX 会话打开 [sources.cxc](../findings-build-7lrd-b-2003-x5m-find-build-ca2-7kwe-top5/ChimeraX/sources.cxc) 读取早版与参照的全套坐标，再打开一个面板命令文件即可重建对应 PNG 和 CXS。通篇相机使用正投影，受体卡通透明度 55%。已给出每幅图的定位框坐标和源图像文件的绝对路径。

- [earlier.cxc](../findings-build-7lrd-b-2003-x5m-find-build-ca2-7kwe-top5/ChimeraX/earlier.cxc)  →  `C:/Users/15919/Desktop/论文草稿/画图/Chimera/BACKUP/Build/7lrd/b-2003-x5m-7kwe/earlier.cxs`
- [upper.cxc](../findings-build-7lrd-b-2003-x5m-find-build-ca2-7kwe-top5/ChimeraX/upper.cxc)  →  `C:/Users/15919/Desktop/论文草稿/画图/Chimera/BACKUP/Build/7lrd/b-2003-x5m-7kwe/upper.cxs`
- [lower.cxc](ChimeraX/lower.cxc)  →  `C:/Users/15919/Desktop/论文草稿/画图/Chimera/BACKUP/Build/7lrd/b-2003-x5m-7kwe/findings-build-7lrd-b-2003-x5m-strict-ca2-7kwe-top5/lower.cxs`
- [later.cxc](../findings-build-7lrd-b-2003-x5m-find-build-ca2-7kwe-top5/ChimeraX/later.cxc)  →  `C:/Users/15919/Desktop/论文草稿/画图/Chimera/BACKUP/Build/7lrd/b-2003-x5m-7kwe/later.cxs`

含完整原图、受体与历史分析模型的病例初始会话为 `C:/Users/15919/Desktop/论文草稿/画图/Chimera/BACKUP/Build/7lrd/initial.cxs`。

原始文件 `/storage/penghongen/LigandSeek/ligand_finding_v1/experiments/7lrd/strict/ca2/attempts/487455-wJJDlxfs/predictions/build/4/poses.sdf` 的 SHA-256 为 `00d99c0a40c1afa82c7abf456085ffaa15586b1e3e89156f0f420dc4d6a639f9`。本页提取材料为 `selected.sdf`，SHA-256 为 `022e8f9d5a43cef4f1bd847086ab962fa6104e003246b5e865c8a65f639d1815`。选取多记录 SDF 中从零计数的第 7 条记录，这条记录在模型原排名第 5 位。

## 本地同文的实验说明

服务器上的原始说明在本地逐字节保存。[7LRD-历史配体简图](<../../../../../追溯文档/source/Findings/7LRD/7LRD-历史配体简图.md>)。
