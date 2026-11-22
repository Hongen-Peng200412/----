# 9E1T B802 图件来源

早版 9E1T v1.1 在这个位点建为 UDP B802，后来的 9E1T v2.0 建为 UGA B802。UDP 为尿苷二磷酸，UGA 为尿苷二磷酸葡萄糖醛酸。本次使用CryoAtom2 重建受体。先搜索整张电镜图。与该实例配对的区域编号为 0，考察顺位第 1，区域与配体的双向覆盖分别为 65.3% 和 81.0%。后续步骤使用该预测区域的中心。Match 对 2 个候选实际评分，原始分数为 UDP 3.5625、UGA 4.21875，UGA 唯一排第一。下图绿色是模型原排名第 5 位的姿态。它与参照的重原子 RMSD 为 2.642 Å。这一姿态位于 2 至 3 Å 之间。在原排名前五中按参照 RMSD 选出这份姿态，选择使用了参考坐标。已核查的 9 个碳立体中心中，0 个与参照不同。按全体沉积实例（4 份）折算，这个区域首次进入 100% 的检查预算。该区域通过了 Find 的默认前景阈值。

## 科学数据

判定与原始排名记录为 `C:/Users/15919/Desktop/_codex_worktrees/LigandSeek-ligand-finding/Findings/cases/9e1t/补充实验/原件/find-match-build-ca2/位点与姿态.json`。下列服务器科学追溯和证据文件均有 D 盘同路径镜像。

- `/storage/penghongen/LigandSeek/ligand_finding_v1/supplement_20261122/figures/history_panels/9e1t/trace.md`
- `/storage/penghongen/LigandSeek/ligand_finding_v1/supplement_20261122/match/figures/9E1T-find-match-build-ca2/trace.md`
- `/storage/penghongen/LigandSeek/ligand_finding_v1/experiments/9e1t/strict/ca2/attempts/487455-rDc62wxC/sites.json`
- `/storage/penghongen/LigandSeek/ligand_finding_v1/supplement_20261122/match/experiments/9e1t/find-match-build/ca2/attempts/489825-01/site-science.json`
- `/storage/penghongen/LigandSeek/ligand_finding_v1/supplement_20261122/match/experiments/9e1t/find-match-build/ca2/attempts/489825-01/predictions/build/0/poses.sdf`
- `/storage/penghongen/LigandSeek/ligand_finding_v1/inputs/9e1t/old.cif`
- `/storage/penghongen/LigandSeek/ligand_finding_v1/inputs/9e1t/reference.cif`
- `/storage/penghongen/LigandSeek/ligand_finding_v1/inputs/9e1t/experiment.map.gz`

## ChimeraX 原生重建

从空白 ChimeraX 会话打开 [sources.cxc](../findings-match-9e1t-a-802-uga-find-match-build-ca2-archive-top1/ChimeraX/sources.cxc) 读取早版与参照的全套坐标，再打开一个面板命令文件即可重建对应 PNG 和 CXS。通篇相机使用正投影，受体卡通透明度 55%。已给出每幅图的定位框坐标和源图像文件的绝对路径。

- [earlier.cxc](../findings-match-9e1t-b-802-uga-find-match-build-ca2-archive-top1/ChimeraX/earlier.cxc)  →  `C:/Users/15919/Desktop/论文草稿/画图/Chimera/BACKUP/Match/9e1t/b-802-uga-archive/earlier.cxs`
- [upper.cxc](../findings-match-9e1t-b-802-uga-find-match-build-ca2-archive-top1/ChimeraX/upper.cxc)  →  `C:/Users/15919/Desktop/论文草稿/画图/Chimera/BACKUP/Match/9e1t/b-802-uga-archive/upper.cxs`
- [lower.cxc](ChimeraX/lower.cxc)  →  `C:/Users/15919/Desktop/论文草稿/画图/Chimera/BACKUP/Match/9e1t/b-802-uga-archive/findings-match-9e1t-b-802-uga-find-match-build-ca2-archive-top5/lower.cxs`
- [later.cxc](../findings-match-9e1t-b-802-uga-find-match-build-ca2-archive-top1/ChimeraX/later.cxc)  →  `C:/Users/15919/Desktop/论文草稿/画图/Chimera/BACKUP/Match/9e1t/b-802-uga-archive/later.cxs`

含完整原图、受体与历史分析模型的病例初始会话为 `C:/Users/15919/Desktop/论文草稿/画图/Chimera/BACKUP/Match/9e1t/initial.cxs`。

原始文件 `/storage/penghongen/LigandSeek/ligand_finding_v1/supplement_20261122/match/experiments/9e1t/find-match-build/ca2/attempts/489825-01/predictions/build/0/poses.sdf` 的 SHA-256 为 `38381bb0909427a20d8eef8d5f83c104e1b42ec0e08e05cb69a91897f4c40e83`。本页提取材料为 `selected.sdf`，SHA-256 为 `371cf2719ddc28b46ba4509a459cd6101a6f08e3d3bf32b601ec87036d7f5bea`。选取多记录 SDF 中从零计数的第 28 条记录，这条记录在模型原排名第 5 位。

## 本地同文的实验说明

服务器上的原始说明在本地逐字节保存。[9E1T-历史配体简图](<../../../../../追溯文档/source/Findings/9E1T/9E1T-历史配体简图.md>) · [9E1T-find-match-build-ca2-科学来源](<../../../../../追溯文档/source/Findings/9E1T/9E1T-find-match-build-ca2-科学来源.md>)。
