# findings-x-9lno-substrate-strict-gt

本页考察 9LNO 的底物口袋。LigandSeek 用早版去配体受体（GT）搜索整张图。区域 1 排在全图第 2。交集占 GT 掩膜的 82.4%、占 CA2 的 95.5%。其中 70 个共同体素距蛋白重原子至少 3 Å，23 个达到主图等值 0.438，两半图的相关系数为 0.52。配准同研究的底物结合结构 9LNM 后，该区域位于底物口袋。该位置与功能一致，但 Match 的胆固醇预测缺少独立化学证据。蓝色为独立 9LNM 中的底物（ABU），绿色只显示本页受体对应的预测区域。

## 实验和参照

本页使用 9LNO 的 substrate pocket，实验条件为 strict-gt，比较参照为 9LNM independent bound substrate and 9LNO half maps。

## 服务器原始追溯与计算文件

- `/storage/penghongen/LigandSeek/ligand_finding_v1/figures/9lno-posthoc/trace.md`，SHA-256 `f1b88e0ca74e82e004c0ba657c41a6b713b11fa0cf87d9d914414ee0fcb6e44e`。
- `/storage/penghongen/LigandSeek/ligand_finding_v1/inputs/9lno/experiment.map.gz`，SHA-256 `7af001b81b95cdeb01e77ebee305a5451aedb069234eac05135ef0b09327e2ad`。
- `/storage/penghongen/LigandSeek/ligand_finding_v1/experiments/9lno/strict/gt/attempts/487455-pZurSFV8/prepared/receptor.cif`，SHA-256 `537d012636e576c1488ec7d83603c7852e42b985f1387c4c9c55f8b7bd8f2b7e`。
- `/storage/penghongen/LigandSeek/ligand_finding_v1/experiments/9lno/strict/gt/attempts/487455-pZurSFV8/predictions/find/blobs/F2_blobs.npz`，SHA-256 `f33ccdee29b1241b22b60ac52d581a4fd3bcb7951dbac2292509d01dfb507eac`。
- `/storage/penghongen/LigandSeek/ligand_finding_v1/experiments/9lno/strict/gt/attempts/487455-pZurSFV8/predictions/find/inputs/density/9lno/exp.npz`，SHA-256 `ef3ba1776868a37368850b0abf5b0ab53306f23ea48a6efdcd3422c47c0b200b`。
- `/storage/penghongen/LigandSeek/ligand_finding_v1/experiments/9lno/strict/gt/attempts/487455-pZurSFV8/predictions/match.json`，SHA-256 `fd0b75beed4e86e8661604603cc3d8e65c9c8000e81e09cd5ec54c06f8a9d0ca`。

## 本地冻结记录与生产入口

- [事后底物口袋证据.json](<../findings-x-9lno-substrate-strict-ca2/frozen_records/事后底物口袋证据.json>)，SHA-256 `a91164a9fa39d6e9064809f843c0a11f691c3d86f2592f16de291ec7670caeac`。

[单页科学声明](<scene.json>)保存本页显示的原件位置、对象与取景。[重建程序](<../findings-x-5wj9-a179-strict-ca2/native_tools/rebuild.py>)读取此声明并调用论文仓库的 ChimeraX 启动器。服务器原件按 `D:/AdaLigand_LigandFinding/server` 镜像，可用 `LIGANDSEEK_SOURCE_MIRROR` 指定另一份镜像。

## 出版产物及重开检查

- [view.cxs](<../../../../Chimera/BACKUP/X/9LNO/findings-x-9lno-substrate-strict-gt/view.cxs>)，SHA-256 `a61e4776c1145b2ccb0f0d4e0260cc588737c4d5343de21d0fb9e7171023e6f7`。
- [view.png](<../../../../Chimera/BACKUP/X/9LNO/findings-x-9lno-substrate-strict-gt/view.png>)，SHA-256 `9b27e7f66999015ea19bab9f8d015f9bf165515f5c04b871814d9d585f406be4`。

[独立进程重开凭据](<reopen.json>)记录图像尺寸、会话对象数，以及原图和重开图缩至 128 × 96 后的通道平均绝对差（0–255）。

## 本地同文的实验说明

服务器上的原始说明在本地逐字节保存。[9LNO-底物口袋的残余密度](<../../../../../追溯文档/source/Findings/9LNO/9LNO-底物口袋的残余密度.md>)。
