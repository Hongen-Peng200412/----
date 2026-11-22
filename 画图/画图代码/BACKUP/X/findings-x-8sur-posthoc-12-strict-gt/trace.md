# findings-x-8sur-posthoc-12-strict-gt

本页考察 8SUR 的二聚体对侧的磷脂样密度。LigandSeek 用早版去配体受体（GT）搜索整张图。检查登记配体以外的区域时，区域 12 与按邻近蛋白配准的 6QP6 的 B 链 1003 位 P1O 相邻。排除蛋白附近的体素后，原图两半之间的密度相关为 0.860。蓝色是参照坐标，绿色是这一条件的正式区域。此处位于二聚体对侧。独立结构中另一份磷脂的坐标也经过这个位置；当前图中具体脂质种类仍待确认。

## 实验和参照

本页使用 8SUR 的 opposite phospholipid pocket，实验条件为 strict-gt，比较参照为 6QP6 chain B residue 1003 (P1O)。

## 服务器原始追溯与计算文件

- `/storage/penghongen/LigandSeek/ligand_finding_v1/figures/8sur/posthoc_foreground_20261122/trace.md`，SHA-256 `75b3228c88490f277142bcb74f34712dcc4eacff3fd35a59b03435e9617ea665`。
- `/storage/penghongen/LigandSeek/ligand_finding_v1/inputs/8sur/experiment.map.gz`，SHA-256 `b8403b12a0979b9ed6912952b2d9992c74d66bb4f3f34f0c744f4b542c3dcc72`。
- `/storage/penghongen/LigandSeek/ligand_finding_v1/inputs/8sur/old.cif`，SHA-256 `1f516830e5cdc2ee26dcf7754e5c8d4d30d85881e5cb492cb6fd3a4e2bc090be`。
- `/storage/penghongen/LigandSeek/ligand_finding_v1/experiments/8sur/strict/gt/attempts/487453-DIcyp6fP/predictions/find/blobs/F2_blobs.npz`，SHA-256 `150089fe1b5e7e5b41b33d702ddf2e775e73e3d4ad25aefe07e3330c5241309f`。
- `/storage/penghongen/LigandSeek/ligand_finding_v1/experiments/8sur/strict/gt/attempts/487453-DIcyp6fP/predictions/find/inputs/density/8sur/exp.npz`，SHA-256 `859fbd2a99c632d0e6a52055a8d0ce94bfe3d6573b954321a3829edf3cffb8a4`。
- `/storage/penghongen/LigandSeek/ligand_finding_v1/experiments/8sur/strict/gt/attempts/487453-DIcyp6fP/predictions/match.json`，SHA-256 `e2365486c96ae3558a950126262beb2689ebefd81c985c273b6c0ea82a3262fd`。
- `/storage/penghongen/LigandSeek/ligand_finding_v1/experiments/8sur/strict/gt/attempts/487453-DIcyp6fP/evaluation/reference.json`，SHA-256 `d648c62e3fda3382175bd7de07a544a145acfd80ff8b77add141e5d9c751dff7`。
- `/storage/penghongen/LigandSeek/ligand_finding_v1/experiments/8sur/strict/gt/attempts/487453-DIcyp6fP/evaluation/accounting.json`，SHA-256 `4dd300e30756f3dddf5fa871913c0d26ce457476443c0aa826ec03874defdff5`。

## 本地冻结记录与生产入口

- [事后位点原图与独立结构.json](<../findings-x-8sur-posthoc-10-strict-ca2/frozen_records/事后位点原图与独立结构.json>)，SHA-256 `b0b01ffbe9b41bc63376aa05931153b6d544303154b8f992682d5f8072091c0a`。
- [事后位点科学补充.md](<../findings-x-8sur-posthoc-10-strict-ca2/frozen_records/事后位点科学补充.md>)，SHA-256 `69fb1484c327e54921842cf60c08226c7887073f933f5742c633d1d6d6671c42`。

[单页科学声明](<scene.json>)保存本页显示的原件位置、对象与取景。[重建程序](<../findings-x-5wj9-a179-strict-ca2/native_tools/rebuild.py>)读取此声明并调用论文仓库的 ChimeraX 启动器。服务器原件按 `D:/AdaLigand_LigandFinding/server` 镜像，可用 `LIGANDSEEK_SOURCE_MIRROR` 指定另一份镜像。

## 出版产物及重开检查

- [view.cxs](<../../../../Chimera/BACKUP/X/8SUR/findings-x-8sur-posthoc-12-strict-gt/view.cxs>)，SHA-256 `3745cdd355161d77b44f6fc65639da4471e4e60d60c8d92800fe73e1454edcfb`。
- [view.png](<../../../../Chimera/BACKUP/X/8SUR/findings-x-8sur-posthoc-12-strict-gt/view.png>)，SHA-256 `0087c8ca92c19c6374ca1d03a40d4fc6bcb5dcbbd8197a6833fdd9193b5ca507`。

[独立进程重开凭据](<reopen.json>)记录图像尺寸、会话对象数，以及原图和重开图缩至 128 × 96 后的通道平均绝对差（0–255）。

## 本地同文的实验说明

服务器上的原始说明在本地逐字节保存。[8SUR-Asn785糖基与脂质样密度](<../../../../../追溯文档/source/Findings/8SUR/8SUR-Asn785糖基与脂质样密度.md>)。
