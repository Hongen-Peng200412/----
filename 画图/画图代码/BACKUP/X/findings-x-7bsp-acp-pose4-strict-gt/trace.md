# findings-x-7bsp-acp-pose4-strict-gt

本页考察 7BSP 的A 链 1101 位 ACP。LigandSeek 用早版去配体受体（GT）搜索整张图。7BSP 原沉积 ACP 与作者在同一张 EMD-30163 上重新对接的 ACP 相差 1.915 Å。图中是本次正式排名第 4 的实际姿态（样本 26），全分子 31 个重原子的固定坐标对称 RMSD 为 1.772 Å，改善 0.143 Å。变化主要位于末端 γ 磷酸。参照属于同图拟合，4 Å 地图仍允许多种解释。 在模型原排名前五中选取距同图参照最近的姿态，这一步用到了比较参照。

## 实验和参照

本页使用 7BSP 的 A1101 ACP，实验条件为 strict-gt，比较参照为 EMERALD, same-map ACP re-docking。

## 服务器原始追溯与计算文件

- `/storage/penghongen/LigandSeek/ligand_finding_v1/figures/7bsp/scientific_analysis/figure_code/trace.md`，SHA-256 `61059f82daee6b44d7620c0f0ac0929b3855fc9a135cdffa6096b445df96f73d`。
- `/storage/penghongen/LigandSeek/ligand_finding_v1/inputs/7bsp/experiment.map.gz`，SHA-256 `20fb3e8fb279d0cea0129fbf26594dc8d7c4733a310a9fb32b1017c3ba8fa99f`。
- `/storage/penghongen/LigandSeek/ligand_finding_v1/experiments/7bsp/strict/gt/attempts/489825-Js4RVCrv/prepared/receptor.cif`，SHA-256 `1885d83495720b04251615a907c66c8abd26a53ac78cfe57c9badf7d4aa2c5e8`。
- `/storage/penghongen/LigandSeek/ligand_finding_v1/experiments/7bsp/strict/gt/attempts/489825-Js4RVCrv/predictions/build.json`，SHA-256 `a909bfffb33fc6d34b0f11b815e118f628293e22516d7e3e190b408126494096`。
- `/storage/penghongen/LigandSeek/ligand_finding_v1/experiments/7bsp/strict/gt/attempts/489825-Js4RVCrv/evaluation/build.json`，SHA-256 `3149f5c59323f7bd02a0372590248976323e136f628c4dd8ef91a12967bc41d7`。

## 本地冻结记录与生产入口

- [external_pose_comparison.json](<../findings-x-7bsp-acp-pose1-build-only-gt/frozen_records/external_pose_comparison.json>)，SHA-256 `a17ae01c3aa2a52c341ee987ee3577ea0418202f8123f0281baea288a2e848fd`。
- [旧中心末端磷酸与构型.md](<../findings-x-7bsp-acp-pose1-build-only-gt/frozen_records/旧中心末端磷酸与构型.md>)，SHA-256 `424819f3fa849dca248f44f8022958a257ab5e34c648c76b6a20ffe07c0c5ff3`。

[单页科学声明](<archived-scene.json>)保存本页显示的原件位置、对象与取景。[重建程序](<../findings-x-5wj9-a179-strict-ca2/native_tools/rebuild.py>)读取此声明并调用论文仓库的 ChimeraX 启动器。服务器原件按 `D:/AdaLigand_LigandFinding/server` 镜像，可用 `LIGANDSEEK_SOURCE_MIRROR` 指定另一份镜像。

## 出版产物及重开检查

- [gt-4.cxs](<../../../../Chimera/BACKUP/X/Native/7BSP/gt-4.cxs>)，SHA-256 `eb22925481cbb6a7f6d3c3246becf81c499694aad3389bb1a2528c0c4c6e6826`。
- [gt-4.png](<../../../../Chimera/BACKUP/X/Native/7BSP/gt-4.png>)，SHA-256 `f3e1ee6b3e01f9dbfa8d0e19094aa49131ca9dea106a4f6dfc57ac782bbf716b`。

[独立进程重开凭据](<reopen.json>)记录图像尺寸、会话对象数，以及原图和重开图缩至 128 × 96 后的通道平均绝对差（0–255）。

## 本地同文的实验说明

服务器上的原始说明在本地逐字节保存。[7BSP-同图ACP磷酸姿态](<../../../../../追溯文档/source/Findings/7BSP/7BSP-同图ACP磷酸姿态.md>)。
