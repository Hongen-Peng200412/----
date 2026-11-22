# findings-x-7xde-supplement-a601-pose4-find-match-build-ca2

本页考察 7XDE 的A 链 601 位 AMP。实验以CryoAtom2 受体（CA2）从整图先找位置，再选身份和建模。沉积模型与 EMERALD-ID 针对同图的解释在配体身份上有分歧。Match 实际选中的分子交给 Build。图中橙色为 原排名第 4，为原排名前五中最近的一份的实际姿态（样本 45），蓝色为作者替代坐标。全部重原子按对称等价关系在本图固定坐标系比较，RMSD 为 0.668 Å，小于 2 Å。原排名前五的评价使用了参照坐标。原沉积 NAD 的腺苷酸端有密度支撑，另一端可能较柔性。现有证据不能排除柔性 NAD 尾部。

## 实验和参照

本页使用 7XDE 的 A601 AMP，实验条件为 find-match-build-ca2，比较参照为 EMERALD-ID author same-map alternative; Figure3/Fig3F.pdb。

## 服务器原始追溯与计算文件

- `/storage/penghongen/LigandSeek/ligand_finding_v1/figures/7xde/scientific_analysis/trace.md`，SHA-256 `21c2170ba0cf40d9d195b3285707aed4e717443137bcb4d54adceaa4eb2b3390`。
- `/storage/penghongen/LigandSeek/ligand_finding_v1/inputs/7xde/experiment.map.gz`，SHA-256 `25c21d3ac39a60b1fc330306e2bf3dbc736b3959d62022eb2df7555ccd6c2eab`。
- `/storage/penghongen/LigandSeek/ligand_finding_v1/experiments/7xde/strict/ca2/attempts/489825-yacn9SBa/prepared/receptor.cif`，SHA-256 `16980759b037c5de64a6b570d6a9814ba8a883359b81ac4b239ec7ddaac09f9e`。
- `/storage/penghongen/LigandSeek/ligand_finding_v1/experiments/7xde/strict/ca2/attempts/489825-yacn9SBa/predictions/find/blobs/F2_blobs.npz`，SHA-256 `f43c7ea0eb8a6dada04e059cc401f1230dffa36c1b7b54f08e1d45dc3134335f`。
- `/storage/penghongen/LigandSeek/ligand_finding_v1/experiments/7xde/strict/ca2/attempts/489825-yacn9SBa/predictions/find/inputs/density/7xde/exp.npz`，SHA-256 `5f80e181690b275b572b73fc5fd43904ab37fa152069fd1b5c96c8add4bdf456`。
- `/storage/penghongen/LigandSeek/ligand_finding_v1/experiments/7xde/strict/ca2/attempts/489825-yacn9SBa/predictions/match.json`，SHA-256 `3f89fe25bf8b499135a8a9b563162e1a6a051a119dc373908e805e523cdfe327`。
- `/storage/penghongen/LigandSeek/ligand_finding_v1/supplement_20261122/match/experiments/7xde/find-match-build/ca2/attempts/489825-01/predictions/build/2/scientific_input.json`，SHA-256 `e9b5c6386abd7ddb24ea9797ddd0163577f80424230c579e1c28cca8ebd1981d`。
- `/storage/penghongen/LigandSeek/ligand_finding_v1/supplement_20261122/match/experiments/7xde/find-match-build/ca2/attempts/489825-01/predictions/build/2/ranking.json`，SHA-256 `5847860a0d277f9bb4d0a8f40d26721472e4890baa49dfbed954788a82d7816b`。
- `/storage/penghongen/LigandSeek/ligand_finding_v1/supplement_20261122/match/experiments/7xde/find-match-build/ca2/attempts/489825-01/predictions/build/2/poses.sdf`，SHA-256 `1d3f243b7f7ec06c4855eaf041a766461ddc954237c2be922ab48366f61b4ab6`。
- `/storage/penghongen/LigandSeek/ligand_finding_v1/inputs/7xde/external_reference.json`，SHA-256 `c0a7e86bbf7c1903441247a96081cb2cfb705a2b10b34b0dca062c0844842123`。

## 本地冻结记录与生产入口

- [位点与姿态.json](<../findings-x-7xde-a601-identity-strict-ca2/frozen_records/补充实验/原件/find-match-build-ca2/位点与姿态.json>)，SHA-256 `b802d39390683e3535ff27547f9d0689a338d6df613a2ebd5c7fb6442256c09e`。

[单页科学声明](<scene.json>)保存本页显示的原件位置、对象与取景。[重建程序](<../findings-x-5wj9-a179-strict-ca2/native_tools/rebuild.py>)读取此声明并调用论文仓库的 ChimeraX 启动器。服务器原件按 `D:/AdaLigand_LigandFinding/server` 镜像，可用 `LIGANDSEEK_SOURCE_MIRROR` 指定另一份镜像。

## 出版产物及重开检查

- [view.cxs](<../../../../Chimera/BACKUP/X/7XDE/findings-x-7xde-supplement-a601-pose4-find-match-build-ca2/view.cxs>)，SHA-256 `91d966f3875d72a065142df24f62e858f7a3d52166218baa54b24269f6281855`。
- [view.png](<../../../../Chimera/BACKUP/X/7XDE/findings-x-7xde-supplement-a601-pose4-find-match-build-ca2/view.png>)，SHA-256 `cbce1ce68514fe9c36c45c80338012a5af30f16b1d46c76bea3aaed7f1460be5`。

[独立进程重开凭据](<reopen.json>)记录图像尺寸、会话对象数，以及原图和重开图缩至 128 × 96 后的通道平均绝对差（0–255）。

## 本地同文的实验说明

服务器上的原始说明在本地逐字节保存。[7XDE-核苷酸身份与可见密度](<../../../../../追溯文档/source/Findings/7XDE/7XDE-核苷酸身份与可见密度.md>)。
