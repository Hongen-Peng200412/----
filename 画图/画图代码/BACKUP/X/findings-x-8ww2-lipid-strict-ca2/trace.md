# findings-x-8ww2-lipid-strict-ca2

本页考察 8WW2 的GPR3 脂质口袋。LigandSeek 用 CryoAtom2 受体（CA2）搜索整张图。整图区域 0 同时覆盖沉积油酸和棕榈酸两份相邻脂质。与油酸的预测侧/参照侧覆盖为 50.5% / 91.3%，与棕榈酸为 34.5% / 72.0%。该区域低于默认阈值，由第一个预算位置进入姿态预测。Match 对油酰乙醇胺的评分稍高。模型将两段脂质合并，首选姿态不能判定头基身份。

## 实验和参照

本页使用 8WW2 的 GPR3 lipid pocket，实验条件为 strict-ca2，比较参照为 8WW2 oleate and 8X2K oleoylethanolamide; separate preparations。

## 服务器原始追溯与计算文件

- `/storage/penghongen/LigandSeek/ligand_finding_v1/figures/8ww2/scientific_analysis/trace.md`，SHA-256 `b82c19df786e9248beddeaccdd4c64b5124d366db5f05b483899c3db00bbaa2d`。
- `/storage/penghongen/LigandSeek/ligand_finding_v1/inputs/8ww2/experiment.map.gz`，SHA-256 `7b97031328f40e5883fe3589253edfab0242a8849b221b5a86c571813f2b5c0d`。
- `/storage/penghongen/LigandSeek/ligand_finding_v1/experiments/8ww2/strict/ca2/attempts/489825-4bnKprTW/prepared/receptor.cif`，SHA-256 `3b1f27c8b805f2eecb83e795dff1df986747a4d7d0fc82f665a1e0ddcc377bd1`。
- `/storage/penghongen/LigandSeek/ligand_finding_v1/experiments/8ww2/strict/ca2/attempts/489825-4bnKprTW/predictions/find/blobs/F2_blobs.npz`，SHA-256 `7963aabdd3728304c2af831f1d9785e67a108093fddb4c074ff983652c3b8159`。
- `/storage/penghongen/LigandSeek/ligand_finding_v1/experiments/8ww2/strict/ca2/attempts/489825-4bnKprTW/predictions/find/inputs/density/8ww2/exp.npz`，SHA-256 `db08e0e299986edbbb83a79b6aedcb09766c174d0be30fb44bde756a7a1b80a5`。
- `/storage/penghongen/LigandSeek/ligand_finding_v1/experiments/8ww2/strict/ca2/attempts/489825-4bnKprTW/predictions/match.json`，SHA-256 `e9820e6dece6dc2668da662512cdf4f02b5c69a28e533b3962505cd563d640ae`。

## 本地冻结记录与生产入口

- [科学分析.md](<frozen_records/科学分析.md>)，SHA-256 `b933d45b50e3aa72b641df094be14befd67744707909c50bee8c1530f2f5bd68`。

[单页科学声明](<archived-scene.json>)保存本页显示的原件位置、对象与取景。[重建程序](<../findings-x-5wj9-a179-strict-ca2/native_tools/rebuild.py>)读取此声明并调用论文仓库的 ChimeraX 启动器。服务器原件按 `D:/AdaLigand_LigandFinding/server` 镜像，可用 `LIGANDSEEK_SOURCE_MIRROR` 指定另一份镜像。

## 出版产物及重开检查

- [ca2-pose.cxs](<../../../../Chimera/BACKUP/X/Native/8WW2/ca2-pose.cxs>)，SHA-256 `ccca9aa3e5b7d2160c8bd5c7d25bacdc1bc813969e0d225ad12b06c342e65bab`。
- [ca2-pose.png](<../../../../Chimera/BACKUP/X/Native/8WW2/ca2-pose.png>)，SHA-256 `69ed13a87f6fb287b2fb8baddda215754189415cc902008014193f88bc8a6150`。

[独立进程重开凭据](<reopen.json>)记录图像尺寸、会话对象数，以及原图和重开图缩至 128 × 96 后的通道平均绝对差（0–255）。

## 本地同文的实验说明

服务器上的原始说明在本地逐字节保存。[8WW2-相邻脂质与独立样品羟基](<../../../../../追溯文档/source/Findings/8WW2/8WW2-相邻脂质与独立样品羟基.md>)。

历史说明中的相对路径按实验工作树解析，完整上下文见[科学分析.md](<C:/Users/15919/Desktop/_codex_worktrees/LigandSeek-ligand-finding/Findings/cases/8ww2/科学分析.md>)。
