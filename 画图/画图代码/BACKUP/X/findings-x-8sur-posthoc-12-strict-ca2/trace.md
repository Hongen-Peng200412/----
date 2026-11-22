# findings-x-8sur-posthoc-12-strict-ca2

本页考察 8SUR 的二聚体对侧的磷脂样密度。LigandSeek 用 CryoAtom2 受体（CA2）搜索整张图。检查登记配体以外的区域时，区域 8 与按邻近蛋白配准的 6QP6 的 B 链 1003 位 P1O 相邻。排除蛋白附近的体素后，原图两半之间的密度相关为 0.835。蓝色是参照坐标，绿色是这一条件的正式区域。此处位于二聚体对侧。独立结构中另一份磷脂的坐标也经过这个位置；当前图中具体脂质种类仍待确认。

## 实验和参照

本页使用 8SUR 的 opposite phospholipid pocket，实验条件为 strict-ca2，比较参照为 6QP6 chain B residue 1003 (P1O)。

## 服务器原始追溯与计算文件

- `/storage/penghongen/LigandSeek/ligand_finding_v1/figures/8sur/posthoc_foreground_20261122/trace.md`，SHA-256 `75b3228c88490f277142bcb74f34712dcc4eacff3fd35a59b03435e9617ea665`。
- `/storage/penghongen/LigandSeek/ligand_finding_v1/inputs/8sur/experiment.map.gz`，SHA-256 `b8403b12a0979b9ed6912952b2d9992c74d66bb4f3f34f0c744f4b542c3dcc72`。
- `/storage/penghongen/LigandSeek/ligand_finding_v1/experiments/8sur/strict/ca2/attempts/487453-IxNuZ2Q5/prepared/receptor.cif`，SHA-256 `452b6dc9074b422a3f1e6d6d04bd15d72169cfb77e452ba3d6b57046797f20ed`。
- `/storage/penghongen/LigandSeek/ligand_finding_v1/experiments/8sur/strict/ca2/attempts/487453-IxNuZ2Q5/predictions/find/blobs/F2_blobs.npz`，SHA-256 `92a99320c2831a02784b749bf8113f0d6b618660dbd4069cdee08c2e247cd736`。
- `/storage/penghongen/LigandSeek/ligand_finding_v1/experiments/8sur/strict/ca2/attempts/487453-IxNuZ2Q5/predictions/find/inputs/density/8sur/exp.npz`，SHA-256 `859fbd2a99c632d0e6a52055a8d0ce94bfe3d6573b954321a3829edf3cffb8a4`。
- `/storage/penghongen/LigandSeek/ligand_finding_v1/experiments/8sur/strict/ca2/attempts/487453-IxNuZ2Q5/predictions/match.json`，SHA-256 `42ce016109854aa6bab5062e19f004bcb11f28bf816d99f9956ff24f0569fe79`。
- `/storage/penghongen/LigandSeek/ligand_finding_v1/experiments/8sur/strict/ca2/attempts/487453-IxNuZ2Q5/evaluation/reference.json`，SHA-256 `5271441fc3dd3a7e7d441d8b82bb19133798cbb490e02e2bd2ddd83059540150`。
- `/storage/penghongen/LigandSeek/ligand_finding_v1/experiments/8sur/strict/ca2/attempts/487453-IxNuZ2Q5/evaluation/accounting.json`，SHA-256 `a980536753f6938407c71b24f09155f7804f5a7dd3295f75e6790713d45de910`。

## 本地冻结记录与生产入口

- [事后位点原图与独立结构.json](<../findings-x-8sur-posthoc-10-strict-ca2/frozen_records/事后位点原图与独立结构.json>)，SHA-256 `b0b01ffbe9b41bc63376aa05931153b6d544303154b8f992682d5f8072091c0a`。
- [事后位点科学补充.md](<../findings-x-8sur-posthoc-10-strict-ca2/frozen_records/事后位点科学补充.md>)，SHA-256 `69fb1484c327e54921842cf60c08226c7887073f933f5742c633d1d6d6671c42`。

[单页科学声明](<scene.json>)保存本页显示的原件位置、对象与取景。[重建程序](<../findings-x-5wj9-a179-strict-ca2/native_tools/rebuild.py>)读取此声明并调用论文仓库的 ChimeraX 启动器。服务器原件按 `D:/AdaLigand_LigandFinding/server` 镜像，可用 `LIGANDSEEK_SOURCE_MIRROR` 指定另一份镜像。

## 出版产物及重开检查

- [view.cxs](<../../../../Chimera/BACKUP/X/8SUR/findings-x-8sur-posthoc-12-strict-ca2/view.cxs>)，SHA-256 `dc6af8e0b07cdd6a8619e7dc68c9986e6e73106efc3c0d7b051f6ce14dc2849c`。
- [view.png](<../../../../Chimera/BACKUP/X/8SUR/findings-x-8sur-posthoc-12-strict-ca2/view.png>)，SHA-256 `773d2fffecda75db6484e87b854515e3fdcfd88eaab67e741ffa2310444306c0`。

[独立进程重开凭据](<reopen.json>)记录图像尺寸、会话对象数，以及原图和重开图缩至 128 × 96 后的通道平均绝对差（0–255）。

## 本地同文的实验说明

服务器上的原始说明在本地逐字节保存。[8SUR-Asn785糖基与脂质样密度](<../../../../../追溯文档/source/Findings/8SUR/8SUR-Asn785糖基与脂质样密度.md>)。
