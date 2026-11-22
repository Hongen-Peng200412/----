# findings-x-8dar-supplement-a901-pose4-match-build-union-gt

本页考察 8DAR 的A 链 901 位 ADP。实验在早版配体中心以早版去配体受体（GT）从候选中选身份，并以实际所选身份建模。沉积模型与 EMERALD-ID 针对同图的解释在配体身份上有分歧。Match 实际选中的分子交给 Build。图中橙色为 原排名第 4，为原排名前五中最近的一份的实际姿态（样本 34），蓝色为作者替代坐标。全部重原子按对称等价关系在本图固定坐标系比较，RMSD 为 0.808 Å，小于 2 Å。原排名前五的评价使用了参照坐标。同图的另一组 902 口袋在原沉积中是 ADP，提供内部对照。901 与 902 不能混为一次独立验证。

## 实验和参照

本页使用 8DAR 的 A901 ADP，实验条件为 match-build-union-gt，比较参照为 EMERALD-ID author same-map alternative; Figure3/Fig3D.pdb。

## 服务器原始追溯与计算文件

- `/storage/penghongen/LigandSeek/ligand_finding_v1/figures/8dar/scientific_analysis/trace.md`，SHA-256 `8e6fe22d76597678acd86eb44b4aab1035c014197bd5e8d58461620cda8bb319`。
- `/storage/penghongen/LigandSeek/ligand_finding_v1/inputs/8dar/experiment.map.gz`，SHA-256 `8de2986741b29f2ea29a7cd2e9cc62aa25c644f7e59e3c558c3ceea325d045a6`。
- `/storage/penghongen/LigandSeek/ligand_finding_v1/experiments/8dar/strict/gt/attempts/487455-cM0IxQaL/prepared/receptor.cif`，SHA-256 `2a5abdbd0cf6aece89e2f7f91366e6a469f1108b5bf568fac540924da3c2374d`。
- `/storage/penghongen/LigandSeek/ligand_finding_v1/supplement_20261122/match/experiments/8dar/match-build-union/gt/attempts/489825-01/predictions/build/0/scientific_input.json`，SHA-256 `39ea24df18511788ed4e4174f01eeae6af97543a8a39b801c5a8c3536c682576`。
- `/storage/penghongen/LigandSeek/ligand_finding_v1/supplement_20261122/match/experiments/8dar/match-build-union/gt/attempts/489825-01/predictions/build/0/ranking.json`，SHA-256 `ee31d3a444557fa1c541949e0e6a52991f94f9d1f8eaae8309294e79ccb0ec49`。
- `/storage/penghongen/LigandSeek/ligand_finding_v1/supplement_20261122/match/experiments/8dar/match-build-union/gt/attempts/489825-01/predictions/build/0/poses.sdf`，SHA-256 `827b9ec145ffe430b609c2d106bdb96bcdb8aa8c36ccb0b99b8c039442601398`。
- `/storage/penghongen/LigandSeek/ligand_finding_v1/inputs/8dar/external_reference.json`，SHA-256 `a8504ceafbf6acc7ace4eb93e48d8cae26011e6958aefb456bc2647ab3b2551c`。

## 本地冻结记录与生产入口

- [位点与姿态.json](<../findings-x-8dar-a901-identity-match-only-ca2/frozen_records/补充实验/原件/match-build-union-gt/位点与姿态.json>)，SHA-256 `cd258eef37e55659f28240b4dc2396e8eca7e4b74a3f24d32761be9d5212903a`。

[单页科学声明](<scene.json>)保存本页显示的原件位置、对象与取景。[重建程序](<../findings-x-5wj9-a179-strict-ca2/native_tools/rebuild.py>)读取此声明并调用论文仓库的 ChimeraX 启动器。服务器原件按 `D:/AdaLigand_LigandFinding/server` 镜像，可用 `LIGANDSEEK_SOURCE_MIRROR` 指定另一份镜像。

## 出版产物及重开检查

- [view.cxs](<../../../../Chimera/BACKUP/X/8DAR/findings-x-8dar-supplement-a901-pose4-match-build-union-gt/view.cxs>)，SHA-256 `3a73502e93831c5f33e026d446f392ae98fa30703d51d9e4aaef1bb895831551`。
- [view.png](<../../../../Chimera/BACKUP/X/8DAR/findings-x-8dar-supplement-a901-pose4-match-build-union-gt/view.png>)，SHA-256 `9c89756aaf181b235cf9269ab16116d025e1c3906a56c35a383281f91d3cf3b9`。

[独立进程重开凭据](<reopen.json>)记录图像尺寸、会话对象数，以及原图和重开图缩至 128 × 96 后的通道平均绝对差（0–255）。

## 本地同文的实验说明

服务器上的原始说明在本地逐字节保存。[8DAR-Cdc48的ATP与ADP](<../../../../../追溯文档/source/Findings/8DAR/8DAR-Cdc48的ATP与ADP.md>)。
