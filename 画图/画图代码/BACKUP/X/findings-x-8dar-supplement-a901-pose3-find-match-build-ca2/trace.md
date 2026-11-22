# findings-x-8dar-supplement-a901-pose3-find-match-build-ca2

本页考察 8DAR 的A 链 901 位 ADP。实验以CryoAtom2 受体（CA2）从整图先找位置，再选身份和建模。沉积模型与 EMERALD-ID 针对同图的解释在配体身份上有分歧。Match 实际选中的分子交给 Build。图中橙色为 原排名第 3，为原排名前五中最近的一份的实际姿态（样本 45），蓝色为作者替代坐标。全部重原子按对称等价关系在本图固定坐标系比较，RMSD 为 0.764 Å，小于 2 Å。原排名前五的评价使用了参照坐标。同图的另一组 902 口袋在原沉积中是 ADP，提供内部对照。901 与 902 不能混为一次独立验证。

## 实验和参照

本页使用 8DAR 的 A901 ADP，实验条件为 find-match-build-ca2，比较参照为 EMERALD-ID author same-map alternative; Figure3/Fig3D.pdb。

## 服务器原始追溯与计算文件

- `/storage/penghongen/LigandSeek/ligand_finding_v1/figures/8dar/scientific_analysis/trace.md`，SHA-256 `8e6fe22d76597678acd86eb44b4aab1035c014197bd5e8d58461620cda8bb319`。
- `/storage/penghongen/LigandSeek/ligand_finding_v1/inputs/8dar/experiment.map.gz`，SHA-256 `8de2986741b29f2ea29a7cd2e9cc62aa25c644f7e59e3c558c3ceea325d045a6`。
- `/storage/penghongen/LigandSeek/ligand_finding_v1/experiments/8dar/strict/ca2/attempts/487455-KK9WB1tm/prepared/receptor.cif`，SHA-256 `943e2bac89b4add74e134192d8c887ad31bde5ae5607157d7526192e209e0b96`。
- `/storage/penghongen/LigandSeek/ligand_finding_v1/experiments/8dar/strict/ca2/attempts/487455-KK9WB1tm/predictions/find/blobs/F2_blobs.npz`，SHA-256 `11802d7050c1e83422a2f01e581b16fd941d180d9b246cad18d0c27602c78c4e`。
- `/storage/penghongen/LigandSeek/ligand_finding_v1/experiments/8dar/strict/ca2/attempts/487455-KK9WB1tm/predictions/find/inputs/density/8dar/exp.npz`，SHA-256 `be9c4a501695fa60b3e809ad83b827b97b677ce8b254e19d77928cfdb8234a68`。
- `/storage/penghongen/LigandSeek/ligand_finding_v1/experiments/8dar/strict/ca2/attempts/487455-KK9WB1tm/predictions/match.json`，SHA-256 `4b1ef9bb39ce0038302ce27f18346ecfd8c9bce51bdc3ee59477f26150c5663b`。
- `/storage/penghongen/LigandSeek/ligand_finding_v1/supplement_20261122/match/experiments/8dar/find-match-build/ca2/attempts/489825-01/predictions/build/1/scientific_input.json`，SHA-256 `70be5be1e067f214051fa82083c9ff173f7d63ca6175d66809fece70c813b634`。
- `/storage/penghongen/LigandSeek/ligand_finding_v1/supplement_20261122/match/experiments/8dar/find-match-build/ca2/attempts/489825-01/predictions/build/1/ranking.json`，SHA-256 `cda3db7e8998815e32c2a54f7d8048de8ba60a64c31209440f093d15ede2bafe`。
- `/storage/penghongen/LigandSeek/ligand_finding_v1/supplement_20261122/match/experiments/8dar/find-match-build/ca2/attempts/489825-01/predictions/build/1/poses.sdf`，SHA-256 `91f2dfb11a37a0961284c70ce59bd0f7ea3cea00c94d97a8d05ba57453274d33`。
- `/storage/penghongen/LigandSeek/ligand_finding_v1/inputs/8dar/external_reference.json`，SHA-256 `a8504ceafbf6acc7ace4eb93e48d8cae26011e6958aefb456bc2647ab3b2551c`。

## 本地冻结记录与生产入口

- [位点与姿态.json](<../findings-x-8dar-a901-identity-match-only-ca2/frozen_records/补充实验/原件/find-match-build-ca2/位点与姿态.json>)，SHA-256 `d39f1349ee3aed1b48e87b5a21264dfc0503b9bd85e9123b129cd6d1beda5f79`。

[单页科学声明](<scene.json>)保存本页显示的原件位置、对象与取景。[重建程序](<../findings-x-5wj9-a179-strict-ca2/native_tools/rebuild.py>)读取此声明并调用论文仓库的 ChimeraX 启动器。服务器原件按 `D:/AdaLigand_LigandFinding/server` 镜像，可用 `LIGANDSEEK_SOURCE_MIRROR` 指定另一份镜像。

## 出版产物及重开检查

- [view.cxs](<../../../../Chimera/BACKUP/X/8DAR/findings-x-8dar-supplement-a901-pose3-find-match-build-ca2/view.cxs>)，SHA-256 `5240210b525b6de4150d356190383f391b6251ac9c3c1426d38fc7a1564db55f`。
- [view.png](<../../../../Chimera/BACKUP/X/8DAR/findings-x-8dar-supplement-a901-pose3-find-match-build-ca2/view.png>)，SHA-256 `194fc385d294fb2b3c49f68956bf5c26f70cdb0e87d22441da569dfcd6dee170`。

[独立进程重开凭据](<reopen.json>)记录图像尺寸、会话对象数，以及原图和重开图缩至 128 × 96 后的通道平均绝对差（0–255）。

## 本地同文的实验说明

服务器上的原始说明在本地逐字节保存。[8DAR-Cdc48的ATP与ADP](<../../../../../追溯文档/source/Findings/8DAR/8DAR-Cdc48的ATP与ADP.md>)。
