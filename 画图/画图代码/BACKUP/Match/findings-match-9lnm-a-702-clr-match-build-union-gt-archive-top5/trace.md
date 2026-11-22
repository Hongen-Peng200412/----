# 9LNM A702 图件来源

早版 9LNM v1.0 在这个位点建为 Y01 A702，后来的 9LNM v2.0 建为 CLR A702。Y01 为胆固醇半琥珀酸酯，CLR 为胆固醇。本次使用早版人工受体。查询中心取自早版 Y01 A702 的已建配体。Match 对 3 个候选实际评分，原始分数为 ABU -0.117188、CLR 4.75、Y01 4.5625，CLR 唯一排第一。下图绿色是模型原排名第 4 位的姿态。它与参照的重原子 RMSD 为 1.460 Å。这一姿态低于 2 Å。在原排名前五中按参照 RMSD 选出这份姿态，选择使用了参考坐标。已核查的 8 个碳立体中心中，5 个与参照不同。

## 科学数据

判定与原始排名记录为 `C:/Users/15919/Desktop/_codex_worktrees/LigandSeek-ligand-finding/Findings/cases/9lnm/补充实验/原件/match-build-union-gt/位点与姿态.json`。下列服务器科学追溯和证据文件均有 D 盘同路径镜像。

- `/storage/penghongen/LigandSeek/ligand_finding_v1/supplement_20261122/figures/history_panels/9lnm/trace.md`
- `/storage/penghongen/LigandSeek/ligand_finding_v1/supplement_20261122/match/figures/9LNM-match-build-union-gt/trace.md`
- `/storage/penghongen/LigandSeek/ligand_finding_v1/supplement_20261122/match/experiments/9lnm/match-only-union/gt/attempts/489825-01/result.json`
- `/storage/penghongen/LigandSeek/ligand_finding_v1/supplement_20261122/match/experiments/9lnm/match-only-union/gt/attempts/489825-01/density_only-106/nxu/9lnm/0.json`
- `/storage/penghongen/LigandSeek/ligand_finding_v1/supplement_20261122/match/experiments/9lnm/match-build-union/gt/attempts/489825-01/site-science.json`
- `/storage/penghongen/LigandSeek/ligand_finding_v1/supplement_20261122/match/experiments/9lnm/match-build-union/gt/attempts/489825-01/predictions/build/0/poses.sdf`
- `/storage/penghongen/LigandSeek/ligand_finding_v1/inputs/9lnm/old.cif`
- `/storage/penghongen/LigandSeek/ligand_finding_v1/inputs/9lnm/reference.cif`
- `/storage/penghongen/LigandSeek/ligand_finding_v1/inputs/9lnm/experiment.map.gz`

## ChimeraX 原生重建

从空白 ChimeraX 会话打开 [sources.cxc](ChimeraX/sources.cxc) 读取早版与参照的全套坐标，再打开一个面板命令文件即可重建对应 PNG 和 CXS。通篇相机使用正投影，受体卡通透明度 55%。已给出每幅图的定位框坐标和源图像文件的绝对路径。

- [earlier.cxc](ChimeraX/earlier.cxc)  →  `C:/Users/15919/Desktop/论文草稿/画图/Chimera/BACKUP/Match/9lnm/a-702-clr-archive/earlier.cxs`
- [upper.cxc](ChimeraX/upper.cxc)  →  `C:/Users/15919/Desktop/论文草稿/画图/Chimera/BACKUP/Match/9lnm/a-702-clr-archive/upper.cxs`
- [lower.cxc](ChimeraX/lower.cxc)  →  `C:/Users/15919/Desktop/论文草稿/画图/Chimera/BACKUP/Match/9lnm/a-702-clr-archive/findings-match-9lnm-a-702-clr-match-build-union-gt-archive-top5/lower.cxs`
- [later.cxc](ChimeraX/later.cxc)  →  `C:/Users/15919/Desktop/论文草稿/画图/Chimera/BACKUP/Match/9lnm/a-702-clr-archive/later.cxs`

含完整原图、受体与历史分析模型的病例初始会话为 `C:/Users/15919/Desktop/论文草稿/画图/Chimera/BACKUP/Match/9lnm/initial.cxs`。

原始文件 `/storage/penghongen/LigandSeek/ligand_finding_v1/supplement_20261122/match/experiments/9lnm/match-build-union/gt/attempts/489825-01/predictions/build/0/poses.sdf` 的 SHA-256 为 `65d9922ba2bb3381a4c63d3637226bb9400cd861955d3b99e7a4bbf198a39d48`。本页提取材料为 `selected.sdf`，SHA-256 为 `b2b949efdf1f6ef14d1ae1f030e5d8c6ac3b58d9d2d580d253c1332c1f2c85bf`。选取多记录 SDF 中从零计数的第 2 条记录，这条记录在模型原排名第 4 位。

## 本地同文的实验说明

服务器上的原始说明在本地逐字节保存。[9LNM-历史配体简图](<../../../../../追溯文档/source/Findings/9LNM/9LNM-历史配体简图.md>) · [9LNM-match-build-union-gt-科学来源](<../../../../../追溯文档/source/Findings/9LNM/9LNM-match-build-union-gt-科学来源.md>)。
