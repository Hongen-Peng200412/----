# 9E1T A802 图件来源

早版 9E1T v1.1 在这个位点建为 UDP A901，后来的 9E1T v2.0 建为 UGA A802。UDP 为尿苷二磷酸，UGA 为尿苷二磷酸葡萄糖醛酸。本次使用早版人工受体。先搜索整张电镜图。与该实例配对的区域编号为 1，考察顺位第 2，区域与配体的双向覆盖分别为 67.8% 和 75.7%。后续步骤使用该预测区域的中心。Match 对 2 个候选实际评分，原始分数为 UDP 3.64062、UGA 3.78125，UGA 唯一排第一。下方蓝色是后版坐标，绿色体积是实际 Find 预测区域。本页的身份结论限于所列实际候选及其分数。按全体沉积实例（4 份）折算，这个区域首次进入 100% 的检查预算。该区域通过了 Find 的默认前景阈值。

## 科学数据

判定与原始排名记录为 `C:/Users/15919/Desktop/_codex_worktrees/LigandSeek-ligand-finding/Findings/cases/9e1t/results/strict/gt.json`。下列服务器科学追溯和证据文件均有 D 盘同路径镜像。

- `/storage/penghongen/LigandSeek/ligand_finding_v1/supplement_20261122/figures/history_panels/9e1t/trace.md`
- `/storage/penghongen/LigandSeek/ligand_finding_v1/experiments/9e1t/strict/gt/attempts/487455-2VQ3RCPV/sites.json`
- `/storage/penghongen/LigandSeek/ligand_finding_v1/experiments/9e1t/strict/gt/attempts/487455-cmRpeVsg/predictions/find/blobs/F2_blobs.npz`
- `/storage/penghongen/LigandSeek/ligand_finding_v1/experiments/9e1t/strict/gt/attempts/487455-cmRpeVsg/predictions/find/inputs/density/9e1t/exp.npz`
- `/storage/penghongen/LigandSeek/ligand_finding_v1/inputs/9e1t/old.cif`
- `/storage/penghongen/LigandSeek/ligand_finding_v1/inputs/9e1t/reference.cif`
- `/storage/penghongen/LigandSeek/ligand_finding_v1/inputs/9e1t/experiment.map.gz`

## ChimeraX 原生重建

从空白 ChimeraX 会话打开 [sources.cxc](../findings-match-9e1t-a-802-uga-find-match-build-ca2-archive-top1/ChimeraX/sources.cxc) 读取早版与参照的全套坐标，再打开一个面板命令文件即可重建对应 PNG 和 CXS。通篇相机使用正投影，受体卡通透明度 55%。已给出每幅图的定位框坐标和源图像文件的绝对路径。

- [earlier.cxc](../findings-match-9e1t-a-802-uga-find-match-build-ca2-archive-top1/ChimeraX/earlier.cxc)  →  `C:/Users/15919/Desktop/论文草稿/画图/Chimera/BACKUP/Match/9e1t/a-802-uga-archive/earlier.cxs`
- [upper.cxc](../findings-match-9e1t-a-802-uga-find-match-build-ca2-archive-top1/ChimeraX/upper.cxc)  →  `C:/Users/15919/Desktop/论文草稿/画图/Chimera/BACKUP/Match/9e1t/a-802-uga-archive/upper.cxs`
- [lower.cxc](ChimeraX/lower.cxc)  →  `C:/Users/15919/Desktop/论文草稿/画图/Chimera/BACKUP/Match/9e1t/a-802-uga-archive/findings-match-9e1t-a-802-uga-strict-gt-archive-match/lower.cxs`
- [later.cxc](../findings-match-9e1t-a-802-uga-find-match-build-ca2-archive-top1/ChimeraX/later.cxc)  →  `C:/Users/15919/Desktop/论文草稿/画图/Chimera/BACKUP/Match/9e1t/a-802-uga-archive/later.cxs`

含完整原图、受体与历史分析模型的病例初始会话为 `C:/Users/15919/Desktop/论文草稿/画图/Chimera/BACKUP/Match/9e1t/initial.cxs`。

原始文件 `/storage/penghongen/LigandSeek/ligand_finding_v1/experiments/9e1t/strict/gt/attempts/487455-cmRpeVsg/predictions/find/blobs/F2_blobs.npz` 的 SHA-256 为 `84a98799ad3b3c310a9192be71321e60f7a810799e363d0cff1ff84a380b5928`。本页提取材料为 `predicted-blob.mrc`，SHA-256 为 `288f1159a98fa1c3ed9afa0185a2fc62035856e1945d85c1f2add7b202426409`。区域编号为 1。F2_blobs.npz 中 blob_index 对应的两个 voxel_offsets 之间的体素。经 xyz 格距和登记中心转换为 MRC。MRC 数据是区域归属掩膜，等值为 0.5。

## 本地同文的实验说明

服务器上的原始说明在本地逐字节保存。[9E1T-历史配体简图](<../../../../../追溯文档/source/Findings/9E1T/9E1T-历史配体简图.md>)。
