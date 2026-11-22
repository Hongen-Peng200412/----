# findings-x-8ww2-lipid-strict-gt

本页考察 8WW2 的GPR3 脂质口袋。LigandSeek 用早版去配体受体（GT）搜索整张图。整图区域 0 同时覆盖沉积油酸和棕榈酸两份相邻脂质。与油酸的预测侧/参照侧覆盖为 50.1% / 90.5%，与棕榈酸为 32.3% / 67.4%。该区域进入默认前景。Match 对油酰乙醇胺的评分稍高。模型将两段脂质合并，首选姿态不能判定头基身份。

## 实验和参照

本页使用 8WW2 的 GPR3 lipid pocket，实验条件为 strict-gt，比较参照为 8WW2 oleate and 8X2K oleoylethanolamide; separate preparations。

## 服务器原始追溯与计算文件

- `/storage/penghongen/LigandSeek/ligand_finding_v1/figures/8ww2/scientific_analysis/trace.md`，SHA-256 `b82c19df786e9248beddeaccdd4c64b5124d366db5f05b483899c3db00bbaa2d`。
- `/storage/penghongen/LigandSeek/ligand_finding_v1/inputs/8ww2/experiment.map.gz`，SHA-256 `7b97031328f40e5883fe3589253edfab0242a8849b221b5a86c571813f2b5c0d`。
- `/storage/penghongen/LigandSeek/ligand_finding_v1/experiments/8ww2/strict/gt/attempts/489825-92TUkowa/prepared/receptor.cif`，SHA-256 `865df98f8cf753fb4126464f8a9b2b02d679e7917c528a6d2da9f6b783172c73`。
- `/storage/penghongen/LigandSeek/ligand_finding_v1/experiments/8ww2/strict/gt/attempts/489825-92TUkowa/predictions/find/blobs/F2_blobs.npz`，SHA-256 `09d23c71b1483311f5c78e7b1e148bdd2bc851fa7468aaa76c67ed533cc51b15`。
- `/storage/penghongen/LigandSeek/ligand_finding_v1/experiments/8ww2/strict/gt/attempts/489825-92TUkowa/predictions/find/inputs/density/8ww2/exp.npz`，SHA-256 `db08e0e299986edbbb83a79b6aedcb09766c174d0be30fb44bde756a7a1b80a5`。
- `/storage/penghongen/LigandSeek/ligand_finding_v1/experiments/8ww2/strict/gt/attempts/489825-92TUkowa/predictions/match.json`，SHA-256 `5fd011610e0cd400f45b513b6aa712039e53f3af9ac95eb4c3ebf8b32f256563`。

## 本地冻结记录与生产入口

- [科学分析.md](<../findings-x-8ww2-lipid-strict-ca2/frozen_records/科学分析.md>)，SHA-256 `b933d45b50e3aa72b641df094be14befd67744707909c50bee8c1530f2f5bd68`。

[单页科学声明](<archived-scene.json>)保存本页显示的原件位置、对象与取景。[重建程序](<../findings-x-5wj9-a179-strict-ca2/native_tools/rebuild.py>)读取此声明并调用论文仓库的 ChimeraX 启动器。服务器原件按 `D:/AdaLigand_LigandFinding/server` 镜像，可用 `LIGANDSEEK_SOURCE_MIRROR` 指定另一份镜像。

## 出版产物及重开检查

- [gt-pose.cxs](<../../../../Chimera/BACKUP/X/Native/8WW2/gt-pose.cxs>)，SHA-256 `afa9410f1b6fdb357f559aa9cffff10f24ed187006b3c615078605ec87b15819`。
- [gt-pose.png](<../../../../Chimera/BACKUP/X/Native/8WW2/gt-pose.png>)，SHA-256 `84349ae9aceef99c541d5ab32c02e594bd64001a23fa287666c816e293fb4eaa`。

[独立进程重开凭据](<reopen.json>)记录图像尺寸、会话对象数，以及原图和重开图缩至 128 × 96 后的通道平均绝对差（0–255）。

## 本地同文的实验说明

服务器上的原始说明在本地逐字节保存。[8WW2-相邻脂质与独立样品羟基](<../../../../../追溯文档/source/Findings/8WW2/8WW2-相邻脂质与独立样品羟基.md>)。
