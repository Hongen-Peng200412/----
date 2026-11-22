# findings-x-9e1t-posthoc-2-strict-ca2

本页考察 9E1T 的A 链金属配位口袋。LigandSeek 用 CryoAtom2 受体（CA2）搜索整张图。检查登记配体以外的区域时，区域 5 与按邻近蛋白配准的 7UI7 的 A 链 801 位 MN 相邻。排除蛋白附近的体素后，原图两半之间的密度相关为 0.904。蓝色是参照坐标，绿色是这一条件的正式区域。已有金属配位结构把信号限定在金属口袋，预测范围大于单个离子。 GT 与 CA2 的互相覆盖为 27.4% / 95.9%，两者未达到双向 30% 的配对条件。

## 实验和参照

本页使用 9E1T 的 A metal-binding pocket，实验条件为 strict-ca2，比较参照为 7UI7 chain A residue 801 (MN)。

## 服务器原始追溯与计算文件

- `/storage/penghongen/LigandSeek/ligand_finding_v1/figures/9e1t/trace.md`，SHA-256 `07e7d1c03d819d03677db50c0126d096c8b74cb9d6088cc3e5d46bfa872f390f`。
- `/storage/penghongen/LigandSeek/ligand_finding_v1/figures/9e1t/posthoc_foreground_20261122/trace.md`，SHA-256 `80b97870d358ed62a23444257253e8bf25d0ef6d4743e3505b474b5fd84a1c39`。
- `/storage/penghongen/LigandSeek/ligand_finding_v1/inputs/9e1t/experiment.map.gz`，SHA-256 `ec0dd741d6b7e4c6636c984cca3bac15f3aa7f3ec6f6d058918d67b92e5bf6a3`。
- `/storage/penghongen/LigandSeek/ligand_finding_v1/experiments/9e1t/strict/ca2/attempts/487455-8IJCt39e/prepared/receptor.cif`，SHA-256 `cbddae58963ee660bbb45938df3970c5d9056c506e18cdfb81caaaa66dbbee7f`。
- `/storage/penghongen/LigandSeek/ligand_finding_v1/experiments/9e1t/strict/ca2/attempts/487455-8IJCt39e/predictions/find/blobs/F2_blobs.npz`，SHA-256 `0f08407ece1feaf7a2e35f52d477db2016f016b69692aa5c9387d3969456566c`。
- `/storage/penghongen/LigandSeek/ligand_finding_v1/experiments/9e1t/strict/ca2/attempts/487455-8IJCt39e/predictions/find/inputs/density/9e1t/exp.npz`，SHA-256 `f77c73997a275fcff41b00a48d0f75a080d9f33bffca4837ffdae7a8f6ee918d`。
- `/storage/penghongen/LigandSeek/ligand_finding_v1/experiments/9e1t/strict/ca2/attempts/487455-8IJCt39e/predictions/match.json`，SHA-256 `aa65e7526ab6c4d77eb6cfa891725a74891477b1415204e1474eb07ec554ff54`。
- `/storage/penghongen/LigandSeek/ligand_finding_v1/experiments/9e1t/strict/ca2/attempts/487455-8IJCt39e/evaluation/reference.json`，SHA-256 `c630c92678d3d40719e5ed100286d30953b66396088654cc65b5892b65528cdc`。
- `/storage/penghongen/LigandSeek/ligand_finding_v1/experiments/9e1t/strict/ca2/attempts/487455-8IJCt39e/evaluation/accounting.json`，SHA-256 `56ba1bedc3842229785b056b1283307a7927042efbd1a40d14a18bdb71a082c2`。

## 本地冻结记录与生产入口

- [事后位点原图与独立结构.json](<frozen_records/事后位点原图与独立结构.json>)，SHA-256 `99733db4485d4cd9bd626fa6e8fe9e9304ef15c40784c539093b12e919902a78`。
- [事后位点科学补充.md](<frozen_records/事后位点科学补充.md>)，SHA-256 `733f831096d6700b0425e9a9ccd95c3d701a1f3658b668238879b4dd5be37751`。

[单页科学声明](<scene.json>)保存本页显示的原件位置、对象与取景。[重建程序](<../findings-x-5wj9-a179-strict-ca2/native_tools/rebuild.py>)读取此声明并调用论文仓库的 ChimeraX 启动器。服务器原件按 `D:/AdaLigand_LigandFinding/server` 镜像，可用 `LIGANDSEEK_SOURCE_MIRROR` 指定另一份镜像。

## 出版产物及重开检查

- [view.cxs](<../../../../Chimera/BACKUP/X/9E1T/findings-x-9e1t-posthoc-2-strict-ca2/view.cxs>)，SHA-256 `bbfabfb8e1430a6faec5eb900bd21f0afd89d0a085943e90a4e53b2d2a5ef133`。
- [view.png](<../../../../Chimera/BACKUP/X/9E1T/findings-x-9e1t-posthoc-2-strict-ca2/view.png>)，SHA-256 `78a1c1faf163bef113fa9a69369495ec09e011fa8fa5e2463b9bf7ac59913364`。

[独立进程重开凭据](<reopen.json>)记录图像尺寸、会话对象数，以及原图和重开图缩至 128 × 96 后的通道平均绝对差（0–255）。

## 本地同文的实验说明

服务器上的原始说明在本地逐字节保存。[9E1T-配体身份修订](<../../../../../追溯文档/source/Findings/9E1T/9E1T-配体身份修订.md>) · [9E1T-Asn148糖基与金属环境](<../../../../../追溯文档/source/Findings/9E1T/9E1T-Asn148糖基与金属环境.md>)。

历史说明中的相对路径按实验工作树解析，完整上下文见[事后位点科学补充.md](<C:/Users/15919/Desktop/_codex_worktrees/LigandSeek-ligand-finding/Findings/cases/9e1t/事后位点科学补充.md>)。
