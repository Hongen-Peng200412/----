# 9LNM A702 图件来源

早版 9LNM v1.0 在这个位点建为 Y01 A702，后来的 9LNM v2.0 建为 CLR A702。Y01 为胆固醇半琥珀酸酯，CLR 为胆固醇。本次使用早版人工受体。先搜索整张电镜图。与该实例配对的区域编号为 3，考察顺位第 4，区域与配体的双向覆盖分别为 99.3% 和 40.2%。后续步骤使用该预测区域的中心。Match 对 2 个候选实际评分，原始分数为 Y01 1.96094、CLR 2.73438，CLR 唯一排第一。下方蓝色是后版坐标，绿色体积是实际 Find 预测区域。本页的身份结论限于所列实际候选及其分数。该区域未越过 Find 的默认前景阈值，依原始区域排名纳入评估。按全体沉积实例（7 份）折算，这个区域首次进入 100% 的检查预算。

## 科学数据

判定与原始排名记录为 `C:/Users/15919/Desktop/_codex_worktrees/LigandSeek-ligand-finding/Findings/cases/9lnm/results/strict-pair/gt.json`。下列服务器科学追溯和证据文件均有 D 盘同路径镜像。

- `/storage/penghongen/LigandSeek/ligand_finding_v1/supplement_20261122/figures/history_panels/9lnm/trace.md`
- `/storage/penghongen/LigandSeek/ligand_finding_v1/experiments/9lnm/strict-pair/gt/attempts/487455-EoQoF4Xi/sites.json`
- `/storage/penghongen/LigandSeek/ligand_finding_v1/experiments/9lnm/strict-pair/gt/attempts/487455-EoQoF4Xi/predictions/find/blobs/F2_blobs.npz`
- `/storage/penghongen/LigandSeek/ligand_finding_v1/experiments/9lnm/strict-pair/gt/attempts/487455-EoQoF4Xi/predictions/find/inputs/density/9lnm/exp.npz`
- `/storage/penghongen/LigandSeek/ligand_finding_v1/inputs/9lnm/old.cif`
- `/storage/penghongen/LigandSeek/ligand_finding_v1/inputs/9lnm/reference.cif`
- `/storage/penghongen/LigandSeek/ligand_finding_v1/inputs/9lnm/experiment.map.gz`

## ChimeraX 原生重建

从空白 ChimeraX 会话打开 [sources.cxc](../findings-match-9lnm-a-702-clr-match-build-union-gt-archive-top5/ChimeraX/sources.cxc) 读取早版与参照的全套坐标，再打开一个面板命令文件即可重建对应 PNG 和 CXS。通篇相机使用正投影，受体卡通透明度 55%。已给出每幅图的定位框坐标和源图像文件的绝对路径。

- [earlier.cxc](../findings-match-9lnm-a-702-clr-match-build-union-gt-archive-top5/ChimeraX/earlier.cxc)  →  `C:/Users/15919/Desktop/论文草稿/画图/Chimera/BACKUP/Match/9lnm/a-702-clr-archive/earlier.cxs`
- [upper.cxc](../findings-match-9lnm-a-702-clr-match-build-union-gt-archive-top5/ChimeraX/upper.cxc)  →  `C:/Users/15919/Desktop/论文草稿/画图/Chimera/BACKUP/Match/9lnm/a-702-clr-archive/upper.cxs`
- [lower.cxc](ChimeraX/lower.cxc)  →  `C:/Users/15919/Desktop/论文草稿/画图/Chimera/BACKUP/Match/9lnm/a-702-clr-archive/findings-match-9lnm-a-702-clr-strict-pair-gt-archive-match/lower.cxs`
- [later.cxc](../findings-match-9lnm-a-702-clr-match-build-union-gt-archive-top5/ChimeraX/later.cxc)  →  `C:/Users/15919/Desktop/论文草稿/画图/Chimera/BACKUP/Match/9lnm/a-702-clr-archive/later.cxs`

含完整原图、受体与历史分析模型的病例初始会话为 `C:/Users/15919/Desktop/论文草稿/画图/Chimera/BACKUP/Match/9lnm/initial.cxs`。

原始文件 `/storage/penghongen/LigandSeek/ligand_finding_v1/experiments/9lnm/strict-pair/gt/attempts/487455-EoQoF4Xi/predictions/find/blobs/F2_blobs.npz` 的 SHA-256 为 `cc352b84951e35b37a8754c7268d17779730f34532d2289b5facbb70b8361771`。本页提取材料为 `predicted-blob.mrc`，SHA-256 为 `fa494e1be09f878e9b33c814c7ee183d32f403bcc9e792e4509c5e25ab3fde5d`。区域编号为 3。F2_blobs.npz 中 blob_index 对应的两个 voxel_offsets 之间的体素。经 xyz 格距和登记中心转换为 MRC。MRC 数据是区域归属掩膜，等值为 0.5。

## 本地同文的实验说明

服务器上的原始说明在本地逐字节保存。[9LNM-历史配体简图](<../../../../../追溯文档/source/Findings/9LNM/9LNM-历史配体简图.md>)。
