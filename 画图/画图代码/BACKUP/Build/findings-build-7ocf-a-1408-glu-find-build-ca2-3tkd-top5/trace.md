# 7OCF A1408 图件来源

早版 7OCF v1.3 在这里建有 GLU A1408。图中以3TKD · 独立晶体 的 GLU B264 为参照。GLU 为谷氨酸。本次使用CryoAtom2 重建受体。右侧为独立晶体结构。使用 58 对口袋受体 Cα 配准后，在固定地图坐标系内比较 9/10 个共有重原子。晶体和电镜实验的样品与构象条件可有差异。先搜索整张电镜图。与该实例配对的区域编号为 19，考察顺位第 20，区域与配体的双向覆盖分别为 71.6% 和 64.9%。后续步骤使用该预测区域的中心。Build 使用给定身份 GLU。下图绿色是模型原排名第 2 位的姿态。它与参照的重原子 RMSD 为 1.174 Å，早版为 1.684 Å，相对改善 0.509 Å。这一姿态低于 2 Å。在原排名前五中按参照 RMSD 选出这份姿态，选择使用了参考坐标。两套结构共同可见的重原子有 9 个，化学模板共有 10 个；早版与预测均用这组共同原子比较。原始三维坐标给出的 Cα 构型为 R，独立晶体参照为 S。按全体沉积实例（34 份）折算，这个区域首次进入 100% 的检查预算。该区域低于 Find 的默认前景阈值，按原始排序扩查时命中。这里用参考实例在已经冻结的 Find 输出中配对区域，再向 Build 提供配体身份；建模中心仍取自该预测区域。

## 科学数据

判定与原始排名记录为 `C:/Users/15919/Desktop/_codex_worktrees/LigandSeek-ligand-finding/Findings/cases/7ocf/external_pose_comparison.json`。下列服务器科学追溯和证据文件均有 D 盘同路径镜像。

- `/storage/penghongen/LigandSeek/ligand_finding_v1/supplement_20261122/figures/history_panels/7ocf/trace.md`
- `/storage/penghongen/LigandSeek/ligand_finding_v1/experiments/7ocf/find-build/ca2/attempts/489825-4Sev1GBI/result.json`
- `/storage/penghongen/LigandSeek/ligand_finding_v1/experiments/7ocf/find-build/ca2/attempts/489825-4Sev1GBI/poses.json`
- `/storage/penghongen/LigandSeek/ligand_finding_v1/experiments/7ocf/find-build/ca2/attempts/489825-4Sev1GBI/predictions/build/19/poses.sdf`
- `/storage/penghongen/LigandSeek/ligand_finding_v1/inputs/7ocf/old.cif`
- `/storage/penghongen/LigandSeek/ligand_finding_v1/supplement_20261122/figures/history_panels/7ocf/inputs/pdb_00003tkd_xyz_v1-4.cif.gz`
- `/storage/penghongen/LigandSeek/ligand_finding_v1/inputs/7ocf/experiment.map.gz`
- `/storage/penghongen/LigandSeek/ligand_finding_v1/inputs/7ocf/external_reference.json`

## ChimeraX 原生重建

从空白 ChimeraX 会话打开 [sources.cxc](../findings-build-7ocf-a-1408-glu-build-only-ca2-3tkd-top5/ChimeraX/sources.cxc) 读取早版与参照的全套坐标，再打开一个面板命令文件即可重建对应 PNG 和 CXS。通篇相机使用正投影，受体卡通透明度 55%。已给出每幅图的定位框坐标和源图像文件的绝对路径。

- [earlier.cxc](../findings-build-7ocf-a-1408-glu-build-only-ca2-3tkd-top5/ChimeraX/earlier.cxc)  →  `C:/Users/15919/Desktop/论文草稿/画图/Chimera/BACKUP/Build/7ocf/a-1408-glu-3tkd/earlier.cxs`
- [upper.cxc](../findings-build-7ocf-a-1408-glu-build-only-ca2-3tkd-top5/ChimeraX/upper.cxc)  →  `C:/Users/15919/Desktop/论文草稿/画图/Chimera/BACKUP/Build/7ocf/a-1408-glu-3tkd/upper.cxs`
- [lower.cxc](ChimeraX/lower.cxc)  →  `C:/Users/15919/Desktop/论文草稿/画图/Chimera/BACKUP/Build/7ocf/a-1408-glu-3tkd/findings-build-7ocf-a-1408-glu-find-build-ca2-3tkd-top5/lower.cxs`
- [later.cxc](../findings-build-7ocf-a-1408-glu-build-only-ca2-3tkd-top5/ChimeraX/later.cxc)  →  `C:/Users/15919/Desktop/论文草稿/画图/Chimera/BACKUP/Build/7ocf/a-1408-glu-3tkd/later.cxs`

含完整原图、受体与历史分析模型的病例初始会话为 `C:/Users/15919/Desktop/论文草稿/画图/Chimera/BACKUP/Build/7ocf/initial.cxs`。

原始文件 `/storage/penghongen/LigandSeek/ligand_finding_v1/experiments/7ocf/find-build/ca2/attempts/489825-4Sev1GBI/predictions/build/19/poses.sdf` 的 SHA-256 为 `d1bbac9067e0c5fd51e1037fb59fb5be9068792d1232f90ab761760b076fe122`。本页提取材料为 `selected.sdf`，SHA-256 为 `eecc966ec1273151bfbdb6a1446c6693937c7877120891fce5a97c224bc3a622`。选取多记录 SDF 中从零计数的第 47 条记录，这条记录在模型原排名第 2 位。

## 本地同文的实验说明

服务器上的原始说明在本地逐字节保存。[7OCF-历史配体简图](<../../../../../追溯文档/source/Findings/7OCF/7OCF-历史配体简图.md>)。
