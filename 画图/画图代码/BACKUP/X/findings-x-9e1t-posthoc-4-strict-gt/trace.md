# findings-x-9e1t-posthoc-4-strict-gt

本页考察 9E1T 的B 链 Asn148 的起始糖。LigandSeek 用早版去配体受体（GT）搜索整张图。检查登记配体以外的区域时，区域 4 与按邻近蛋白配准的 7ZVJ 的 A 链 801 位 NAG 相邻。排除蛋白附近的体素后，原图两半之间的密度相关为 0.871。蓝色是参照坐标，绿色是这一条件的正式区域。Asn 侧链和 N-糖基化序列一起支持连接起始糖，无法决定整条糖链。

## 实验和参照

本页使用 9E1T 的 B148 N-glycan，实验条件为 strict-gt，比较参照为 7ZVJ chain A residue 801 (NAG)。

## 服务器原始追溯与计算文件

- `/storage/penghongen/LigandSeek/ligand_finding_v1/figures/9e1t/trace.md`，SHA-256 `07e7d1c03d819d03677db50c0126d096c8b74cb9d6088cc3e5d46bfa872f390f`。
- `/storage/penghongen/LigandSeek/ligand_finding_v1/figures/9e1t/posthoc_foreground_20261122/trace.md`，SHA-256 `80b97870d358ed62a23444257253e8bf25d0ef6d4743e3505b474b5fd84a1c39`。
- `/storage/penghongen/LigandSeek/ligand_finding_v1/inputs/9e1t/experiment.map.gz`，SHA-256 `ec0dd741d6b7e4c6636c984cca3bac15f3aa7f3ec6f6d058918d67b92e5bf6a3`。
- `/storage/penghongen/LigandSeek/ligand_finding_v1/experiments/9e1t/strict/gt/attempts/487455-cmRpeVsg/prepared/receptor.cif`，SHA-256 `e65707ff041292b260a1c7f5b7ea96a715b41296fc1418621898cb339400bbc3`。
- `/storage/penghongen/LigandSeek/ligand_finding_v1/experiments/9e1t/strict/gt/attempts/487455-cmRpeVsg/predictions/find/blobs/F2_blobs.npz`，SHA-256 `84a98799ad3b3c310a9192be71321e60f7a810799e363d0cff1ff84a380b5928`。
- `/storage/penghongen/LigandSeek/ligand_finding_v1/experiments/9e1t/strict/gt/attempts/487455-cmRpeVsg/predictions/find/inputs/density/9e1t/exp.npz`，SHA-256 `f77c73997a275fcff41b00a48d0f75a080d9f33bffca4837ffdae7a8f6ee918d`。
- `/storage/penghongen/LigandSeek/ligand_finding_v1/experiments/9e1t/strict/gt/attempts/487455-cmRpeVsg/predictions/match.json`，SHA-256 `c67a37de389d8abb077fc2f33fc743d1cd818f7955efdd003b33b0ec6b2ee59d`。
- `/storage/penghongen/LigandSeek/ligand_finding_v1/experiments/9e1t/strict/gt/attempts/487455-cmRpeVsg/evaluation/reference.json`，SHA-256 `4a80d883b7eeed93086d99e1b9fbf20c06470143e6a1583817232e4de725c227`。
- `/storage/penghongen/LigandSeek/ligand_finding_v1/experiments/9e1t/strict/gt/attempts/487455-cmRpeVsg/evaluation/accounting.json`，SHA-256 `56ba1bedc3842229785b056b1283307a7927042efbd1a40d14a18bdb71a082c2`。

## 本地冻结记录与生产入口

- [事后位点原图与独立结构.json](<../findings-x-9e1t-posthoc-2-strict-ca2/frozen_records/事后位点原图与独立结构.json>)，SHA-256 `99733db4485d4cd9bd626fa6e8fe9e9304ef15c40784c539093b12e919902a78`。
- [事后位点科学补充.md](<../findings-x-9e1t-posthoc-2-strict-ca2/frozen_records/事后位点科学补充.md>)，SHA-256 `733f831096d6700b0425e9a9ccd95c3d701a1f3658b668238879b4dd5be37751`。

[单页科学声明](<scene.json>)保存本页显示的原件位置、对象与取景。[重建程序](<../findings-x-5wj9-a179-strict-ca2/native_tools/rebuild.py>)读取此声明并调用论文仓库的 ChimeraX 启动器。服务器原件按 `D:/AdaLigand_LigandFinding/server` 镜像，可用 `LIGANDSEEK_SOURCE_MIRROR` 指定另一份镜像。

## 出版产物及重开检查

- [view.cxs](<../../../../Chimera/BACKUP/X/9E1T/findings-x-9e1t-posthoc-4-strict-gt/view.cxs>)，SHA-256 `12cec1bc887c341b75db17fe7c37cf84f52b4f086d01cb7b67aca349b0e39a87`。
- [view.png](<../../../../Chimera/BACKUP/X/9E1T/findings-x-9e1t-posthoc-4-strict-gt/view.png>)，SHA-256 `7f6651608d5596d6c5e7e023f38b87d138d6020ec728995f5dfa9cdd6fca0a79`。

[独立进程重开凭据](<reopen.json>)记录图像尺寸、会话对象数，以及原图和重开图缩至 128 × 96 后的通道平均绝对差（0–255）。

## 本地同文的实验说明

服务器上的原始说明在本地逐字节保存。[9E1T-配体身份修订](<../../../../../追溯文档/source/Findings/9E1T/9E1T-配体身份修订.md>) · [9E1T-Asn148糖基与金属环境](<../../../../../追溯文档/source/Findings/9E1T/9E1T-Asn148糖基与金属环境.md>)。
