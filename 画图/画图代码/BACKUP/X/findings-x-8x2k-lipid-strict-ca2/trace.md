# findings-x-8x2k-lipid-strict-ca2

本页考察 8X2K 的GPR3 脂质口袋。LigandSeek 用 CryoAtom2 受体（CA2）搜索整张图。整图区域与本图油酰乙醇胺的预测侧/参照侧覆盖为 81.3% / 84.4%。油酸得 7.6875，油酰乙醇胺得 7.59375。本样品羟乙基的三个原子均达到主图推荐等值 0.5，辅助区分两个头基。油酸尾链可与参考酰链重合，无法因此确认头基。

## 实验和参照

本页使用 8X2K 的 GPR3 lipid pocket，实验条件为 strict-ca2，比较参照为 8WW2 oleate and 8X2K oleoylethanolamide; separate preparations。

## 服务器原始追溯与计算文件

- `/storage/penghongen/LigandSeek/ligand_finding_v1/figures/8x2k/strict_gt_ca2_headgroup_20261122/trace.md`，SHA-256 `121bc82cda35af9016d1469a129d0263baceb19cb1a34c3df55a4ae34c49faf6`。
- `/storage/penghongen/LigandSeek/ligand_finding_v1/inputs/8x2k/experiment.map.gz`，SHA-256 `2fe2d8e00080445df177f210f86af3d4407b6999b24a0eff46120c2b0ec87db6`。
- `/storage/penghongen/LigandSeek/ligand_finding_v1/experiments/8x2k/strict/ca2/attempts/487453-gqMv7LX8/prepared/receptor.cif`，SHA-256 `01c862b7736c97fb4c951e5cb71fe35ca22b69daf87015a29e52f43a77aed980`。
- `/storage/penghongen/LigandSeek/ligand_finding_v1/experiments/8x2k/strict/ca2/attempts/487453-gqMv7LX8/predictions/find/blobs/F2_blobs.npz`，SHA-256 `047b6324eb6f27e22c67eec969b83bc64c0a5e745a11a113da5482bf85f9d0b7`。
- `/storage/penghongen/LigandSeek/ligand_finding_v1/experiments/8x2k/strict/ca2/attempts/487453-gqMv7LX8/predictions/find/inputs/density/8x2k/exp.npz`，SHA-256 `c29cef12419130da0d536192618ae73b9bafaf72443c3cf85a6b8afa300c72db`。
- `/storage/penghongen/LigandSeek/ligand_finding_v1/experiments/8x2k/strict/ca2/attempts/487453-gqMv7LX8/predictions/match.json`，SHA-256 `62be79d9e7604f0773900cccd0d659541db3a57fbfa60e15582ca2c6d5f66183`。

## 本地冻结记录与生产入口

- [科学分析.md](<frozen_records/科学分析.md>)，SHA-256 `b2f73bcef51994732b10f4ee9dfcda75610e5b0dbc1d978184f8bc7d64ace487`。

[单页科学声明](<archived-scene.json>)保存本页显示的原件位置、对象与取景。[重建程序](<../findings-x-5wj9-a179-strict-ca2/native_tools/rebuild.py>)读取此声明并调用论文仓库的 ChimeraX 启动器。服务器原件按 `D:/AdaLigand_LigandFinding/server` 镜像，可用 `LIGANDSEEK_SOURCE_MIRROR` 指定另一份镜像。

## 出版产物及重开检查

- [ca2-rank1.cxs](<../../../../Chimera/BACKUP/X/Native/8X2K/both-receptors/ca2-rank1.cxs>)，SHA-256 `5dfd8f18da354f5f3ab657263dbf7a5deeafc0344bcc068cf43be5916de73dd9`。
- [ca2-rank1.png](<../../../../Chimera/BACKUP/X/Native/8X2K/both-receptors/ca2-rank1.png>)，SHA-256 `6be129068ba050ef75594762e20c571a380b92f5cf7eea178d31daf49bd45890`。

[独立进程重开凭据](<reopen.json>)记录图像尺寸、会话对象数，以及原图和重开图缩至 128 × 96 后的通道平均绝对差（0–255）。

## 本地同文的实验说明

服务器上的原始说明在本地逐字节保存。[8X2K-两种受体与脂质头基](<../../../../../追溯文档/source/Findings/8X2K/8X2K-两种受体与脂质头基.md>)。

历史说明中的相对路径按实验工作树解析，完整上下文见[科学分析.md](<C:/Users/15919/Desktop/_codex_worktrees/LigandSeek-ligand-finding/Findings/cases/8x2k/科学分析.md>)。
