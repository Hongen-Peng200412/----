# 6UI9 A1201 图件来源

早版 6UI9 v1.2 在这里建有 ACO A1202。图中以6UI9 v2.1 的 ACO A1201 为参照。ACO 为乙酰辅酶 A。本次使用CryoAtom2 重建受体。先搜索整张电镜图。与该实例配对的区域编号为 0，考察顺位第 1，区域与配体的双向覆盖分别为 80.2% 和 68.1%。后续步骤使用该预测区域的中心。Build 使用给定身份 ACO。下图绿色是模型原排名第 2 位的姿态。它与参照的重原子 RMSD 为 1.280 Å，早版为 1.293 Å，相对改善 0.013 Å。这一姿态低于 2 Å。在原排名前五中按参照 RMSD 选出这份姿态，选择使用了参考坐标。橙色、蓝色和绿色分别标记整份乙酰辅酶 A 的对应坐标；图中延伸的长链和多磷酸部分属于该分子。按全体沉积实例（12 份）折算，这个区域首次进入 100% 的检查预算。该区域通过了 Find 的默认前景阈值。这里用参考实例在已经冻结的 Find 输出中配对区域，再向 Build 提供配体身份；建模中心仍取自该预测区域。

## 科学数据

判定与原始排名记录为 `C:/Users/15919/Desktop/_codex_worktrees/LigandSeek-ligand-finding/Findings/cases/6ui9/results/find-build/ca2.json`。下列服务器科学追溯和证据文件均有 D 盘同路径镜像。

- `/storage/penghongen/LigandSeek/ligand_finding_v1/supplement_20261122/figures/history_panels/6ui9/trace.md`
- `/storage/penghongen/LigandSeek/ligand_finding_v1/experiments/6ui9/find-build/ca2/attempts/489825-5avO4nRF/result.json`
- `/storage/penghongen/LigandSeek/ligand_finding_v1/experiments/6ui9/find-build/ca2/attempts/489825-5avO4nRF/poses.json`
- `/storage/penghongen/LigandSeek/ligand_finding_v1/experiments/6ui9/find-build/ca2/attempts/489825-5avO4nRF/predictions/build/0/poses.sdf`
- `/storage/penghongen/LigandSeek/ligand_finding_v1/inputs/6ui9/old.cif`
- `/storage/penghongen/LigandSeek/ligand_finding_v1/inputs/6ui9/reference.cif`
- `/storage/penghongen/LigandSeek/ligand_finding_v1/inputs/6ui9/experiment.map.gz`

## ChimeraX 原生重建

从空白 ChimeraX 会话打开 [sources.cxc](../findings-build-6ui9-a-1201-aco-build-only-ca2-archive-top5/ChimeraX/sources.cxc) 读取早版与参照的全套坐标，再打开一个面板命令文件即可重建对应 PNG 和 CXS。通篇相机使用正投影，受体卡通透明度 55%。已给出每幅图的定位框坐标和源图像文件的绝对路径。

- [earlier.cxc](../findings-build-6ui9-a-1201-aco-build-only-ca2-archive-top5/ChimeraX/earlier.cxc)  →  `C:/Users/15919/Desktop/论文草稿/画图/Chimera/BACKUP/Build/6ui9/a-1201-aco-archive/earlier.cxs`
- [upper.cxc](../findings-build-6ui9-a-1201-aco-build-only-ca2-archive-top5/ChimeraX/upper.cxc)  →  `C:/Users/15919/Desktop/论文草稿/画图/Chimera/BACKUP/Build/6ui9/a-1201-aco-archive/upper.cxs`
- [lower.cxc](ChimeraX/lower.cxc)  →  `C:/Users/15919/Desktop/论文草稿/画图/Chimera/BACKUP/Build/6ui9/a-1201-aco-archive/findings-build-6ui9-a-1201-aco-find-build-ca2-archive-top5/lower.cxs`
- [later.cxc](../findings-build-6ui9-a-1201-aco-build-only-ca2-archive-top5/ChimeraX/later.cxc)  →  `C:/Users/15919/Desktop/论文草稿/画图/Chimera/BACKUP/Build/6ui9/a-1201-aco-archive/later.cxs`

含完整原图、受体与历史分析模型的病例初始会话为 `C:/Users/15919/Desktop/论文草稿/画图/Chimera/BACKUP/Build/6ui9/initial.cxs`。

原始文件 `/storage/penghongen/LigandSeek/ligand_finding_v1/experiments/6ui9/find-build/ca2/attempts/489825-5avO4nRF/predictions/build/0/poses.sdf` 的 SHA-256 为 `86ca82f6228ae521f78dc5ef524bf962f9c9c33514db3331a2f9e34cda8e10ee`。本页提取材料为 `selected.sdf`，SHA-256 为 `a911117191999c48bc8103f801fd85fea9e9acc7ad6cdb0e6aeefde469350fca`。选取多记录 SDF 中从零计数的第 47 条记录，这条记录在模型原排名第 2 位。

## 本地同文的实验说明

服务器上的原始说明在本地逐字节保存。[6UI9-历史配体简图](<../../../../../追溯文档/source/Findings/6UI9/6UI9-历史配体简图.md>)。
