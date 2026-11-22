# findings-x-7bsp-acp-pose5-build-only-ca2

本页考察 7BSP 的A 链 1101 位 ACP。实验提供早版位点和身份，用 CryoAtom2 受体（CA2）生成姿态。7BSP 原沉积 ACP 与作者在同一张 EMD-30163 上重新对接的 ACP 相差 1.915 Å。图中是本次正式排名第 5 的实际姿态（样本 0），全分子 31 个重原子的固定坐标对称 RMSD 为 1.872 Å，改善 0.043 Å。这项小幅整体改善来自其余 27 个原子（RMSD 1.130 Å）。末端 γ 磷酸四个原子的 RMSD 从 3.642 Å 增至 4.307 Å，四个原子在推荐等值下均未得到密度支持。参照属于同图拟合，4 Å 地图仍允许多种解释。 在模型原排名前五中选取距同图参照最近的姿态，这一步用到了比较参照。

## 实验和参照

本页使用 7BSP 的 A1101 ACP，实验条件为 build-only-ca2，比较参照为 EMERALD, same-map ACP re-docking。

## 服务器原始追溯与计算文件

- `/storage/penghongen/LigandSeek/ligand_finding_v1/figures/7bsp-oldcenter/trace.md`，SHA-256 `2c399b9efcf441f796893e54c09377be2be966317cde8a62ce8bfe63c16efd95`。
- `/storage/penghongen/LigandSeek/ligand_finding_v1/inputs/7bsp/experiment.map.gz`，SHA-256 `20fb3e8fb279d0cea0129fbf26594dc8d7c4733a310a9fb32b1017c3ba8fa99f`。
- `/storage/penghongen/LigandSeek/ligand_finding_v1/experiments/7bsp/strict/ca2/attempts/489825-7S3be7Iq/prepared/receptor.cif`，SHA-256 `6da366cd86d2dc765cf95f83c9ae788eaaadc02a25a940208af473cf01ec251f`。
- `/storage/penghongen/LigandSeek/ligand_finding_v1/experiments/7bsp/build-only/ca2/attempts/487453-TfDngkVn/predictions/build.json`，SHA-256 `13b657f78d665cc5bbed2ff3d5fde11808b339f9e2b58695427e92b876c4ab25`。
- `/storage/penghongen/LigandSeek/ligand_finding_v1/experiments/7bsp/build-only/ca2/attempts/487453-TfDngkVn/poses.json`，SHA-256 `ed862c3e653495b156ae2b036a20551c32899023cd1fdfba18e5f39f8681806e`。

## 本地冻结记录与生产入口

- [external_pose_comparison.json](<../findings-x-7bsp-acp-pose1-build-only-gt/frozen_records/external_pose_comparison.json>)，SHA-256 `a17ae01c3aa2a52c341ee987ee3577ea0418202f8123f0281baea288a2e848fd`。
- [旧中心末端磷酸与构型.md](<../findings-x-7bsp-acp-pose1-build-only-gt/frozen_records/旧中心末端磷酸与构型.md>)，SHA-256 `424819f3fa849dca248f44f8022958a257ab5e34c648c76b6a20ffe07c0c5ff3`。

[单页科学声明](<archived-scene.json>)保存本页显示的原件位置、对象与取景。[重建程序](<../findings-x-5wj9-a179-strict-ca2/native_tools/rebuild.py>)读取此声明并调用论文仓库的 ChimeraX 启动器。服务器原件按 `D:/AdaLigand_LigandFinding/server` 镜像，可用 `LIGANDSEEK_SOURCE_MIRROR` 指定另一份镜像。

## 出版产物及重开检查

- [ca2-fifth.cxs](<../../../../Chimera/BACKUP/X/Native/7BSP-oldcenter/ca2-fifth.cxs>)，SHA-256 `3ff191c3a47a74535d823226fdd68c61712fa336426bff8ee8059e3a5eeac1f5`。
- [ca2-fifth.png](<../../../../Chimera/BACKUP/X/Native/7BSP-oldcenter/ca2-fifth.png>)，SHA-256 `4588b28d31e446c97717b7f4a6ea788dc3a89f8b7170fde7d03cc88e0f74800e`。

[独立进程重开凭据](<reopen.json>)记录图像尺寸、会话对象数，以及原图和重开图缩至 128 × 96 后的通道平均绝对差（0–255）。

## 本地同文的实验说明

服务器上的原始说明在本地逐字节保存。[7BSP-旧中心ACP末端磷酸与同图重拟合](<../../../../../追溯文档/source/Findings/7BSP/7BSP-旧中心ACP末端磷酸与同图重拟合.md>)。
