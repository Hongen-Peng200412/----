# findings-x-7bsp-acp-pose1-build-only-gt

本页考察 7BSP 的A 链 1101 位 ACP。实验提供早版位点和身份，用早版去配体受体（GT）生成姿态。7BSP 原沉积 ACP 与作者在同一张 EMD-30163 上重新对接的 ACP 相差 1.915 Å。图中是本次正式排名第 1 的实际姿态（样本 47），全分子 31 个重原子的固定坐标对称 RMSD 为 1.283 Å，改善 0.632 Å。变化主要位于末端 γ 磷酸。参照属于同图拟合，4 Å 地图仍允许多种解释。 该首选同时是原排名前五中距参照最近的一份，两个结果共用本页。

## 实验和参照

本页使用 7BSP 的 A1101 ACP，实验条件为 build-only-gt，比较参照为 EMERALD, same-map ACP re-docking。

## 服务器原始追溯与计算文件

- `/storage/penghongen/LigandSeek/ligand_finding_v1/figures/7bsp-oldcenter/trace.md`，SHA-256 `2c399b9efcf441f796893e54c09377be2be966317cde8a62ce8bfe63c16efd95`。
- `/storage/penghongen/LigandSeek/ligand_finding_v1/inputs/7bsp/experiment.map.gz`，SHA-256 `20fb3e8fb279d0cea0129fbf26594dc8d7c4733a310a9fb32b1017c3ba8fa99f`。
- `/storage/penghongen/LigandSeek/ligand_finding_v1/experiments/7bsp/strict/gt/attempts/489825-Js4RVCrv/prepared/receptor.cif`，SHA-256 `1885d83495720b04251615a907c66c8abd26a53ac78cfe57c9badf7d4aa2c5e8`。
- `/storage/penghongen/LigandSeek/ligand_finding_v1/experiments/7bsp/build-only/gt/attempts/487453-CMvlj73u/predictions/build.json`，SHA-256 `00030494b7bae130b96983342a3b95cf647b2afba4843f24c3fbd7d8b77b0b9b`。
- `/storage/penghongen/LigandSeek/ligand_finding_v1/experiments/7bsp/build-only/gt/attempts/487453-CMvlj73u/poses.json`，SHA-256 `ce878ba5a872456320b0255b2e769799bc82cb7a1e51fc73bcec6f05713b087c`。

## 本地冻结记录与生产入口

- [external_pose_comparison.json](<frozen_records/external_pose_comparison.json>)，SHA-256 `a17ae01c3aa2a52c341ee987ee3577ea0418202f8123f0281baea288a2e848fd`。
- [旧中心末端磷酸与构型.md](<frozen_records/旧中心末端磷酸与构型.md>)，SHA-256 `424819f3fa849dca248f44f8022958a257ab5e34c648c76b6a20ffe07c0c5ff3`。

[单页科学声明](<archived-scene.json>)保存本页显示的原件位置、对象与取景。[重建程序](<../findings-x-5wj9-a179-strict-ca2/native_tools/rebuild.py>)读取此声明并调用论文仓库的 ChimeraX 启动器。服务器原件按 `D:/AdaLigand_LigandFinding/server` 镜像，可用 `LIGANDSEEK_SOURCE_MIRROR` 指定另一份镜像。

## 出版产物及重开检查

- [gt-first.cxs](<../../../../Chimera/BACKUP/X/Native/7BSP-oldcenter/gt-first.cxs>)，SHA-256 `c1da59a65b294c2b3b9f9b5d721b1a83a5d124903913b599ca8f937a017f9198`。
- [gt-first.png](<../../../../Chimera/BACKUP/X/Native/7BSP-oldcenter/gt-first.png>)，SHA-256 `d4db732c5117a1beedfc01bb133656340b23493f8ec89ebc5c9efdde39f14bd6`。

[独立进程重开凭据](<reopen.json>)记录图像尺寸、会话对象数，以及原图和重开图缩至 128 × 96 后的通道平均绝对差（0–255）。

## 本地同文的实验说明

服务器上的原始说明在本地逐字节保存。[7BSP-旧中心ACP末端磷酸与同图重拟合](<../../../../../追溯文档/source/Findings/7BSP/7BSP-旧中心ACP末端磷酸与同图重拟合.md>)。

历史说明中的相对路径按实验工作树解析，完整上下文见[旧中心末端磷酸与构型.md](<C:/Users/15919/Desktop/_codex_worktrees/LigandSeek-ligand-finding/Findings/cases/7bsp/旧中心末端磷酸与构型.md>)。
