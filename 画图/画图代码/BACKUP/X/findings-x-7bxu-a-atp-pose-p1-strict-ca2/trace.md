# findings-x-7bxu-a-atp-pose-p1-strict-ca2

本页考察 7BXU 的A 链 ATP 口袋。LigandSeek 用 CryoAtom2 受体（CA2）搜索整张图。按对应亚基蛋白配准独立样品 7JM7 中的 ATP，比较整图定位、Match 选 ATP 后得到的真实构象。橙色为实际送交的第 1 名姿态（SDF 样本 2），蓝色为上述参照。以整分子全部重原子在目标地图固定坐标系进行对称等价比较，RMSD 为 0.917 Å，小于 2 Å。该姿态是模型首选，也是原排名前五中距参照最近的姿态，两者共用本页。几何相近仍不足以证明本样品的化学身份和占有率。

## 实验和参照

本页使用 7BXU 的 A ATP，实验条件为 strict-ca2，比较参照为 7JM7 ATP transferred by the local protein。

## 服务器原始追溯与计算文件

- `/storage/penghongen/LigandSeek/ligand_finding_v1/figures/7bxu/scientific_analysis/trace.md`，SHA-256 `e9d1c8899a3ee841557e4b81e6529d35a09a1b30f38f43e2a61c50527eaecd7d`。
- `/storage/penghongen/LigandSeek/ligand_finding_v1/inputs/7bxu/experiment.map.gz`，SHA-256 `40b19c569d3cf574cccec10aec2dffc05da8c767b314b72c52764b008b805d0d`。
- `/storage/penghongen/LigandSeek/ligand_finding_v1/experiments/7bxu/strict/ca2/attempts/489825-Lejm7dMk/prepared/receptor.cif`，SHA-256 `51c4a0f5e66f259d2307bac50532da071f2debd30a34ec2ae72634b6223fccd2`。
- `/storage/penghongen/LigandSeek/ligand_finding_v1/experiments/7bxu/strict/ca2/attempts/489825-Lejm7dMk/predictions/find/blobs/F2_blobs.npz`，SHA-256 `b17e7834f1e67c36acac2924b7a769e4adc2300473916b70c3a822dd2c8fc322`。
- `/storage/penghongen/LigandSeek/ligand_finding_v1/experiments/7bxu/strict/ca2/attempts/489825-Lejm7dMk/predictions/find/inputs/density/7bxu/exp.npz`，SHA-256 `927a6905f072e67c2e1a2a85ec4829a68f76d490d454b1866ebc97ca14a94c72`。
- `/storage/penghongen/LigandSeek/ligand_finding_v1/experiments/7bxu/strict/ca2/attempts/489825-Lejm7dMk/predictions/match.json`，SHA-256 `fa230b58a4aacdcb6538072548e9852410611ce2c97e7e9a512c079b7ad0f1ce`。
- `/storage/penghongen/LigandSeek/ligand_finding_v1/experiments/7bxu/strict/ca2/attempts/489825-Lejm7dMk/predictions/build/0/poses.sdf`，SHA-256 `188fc7229dca5dff9656b00c8ab0a09380331314ed7cfbec370ded4f627d9fc8`。
- `/storage/penghongen/LigandSeek/ligand_finding_v1/experiments/7bxu/strict/ca2/attempts/489825-Lejm7dMk/predictions/build/0/ranking.json`，SHA-256 `1de6661e46d41864caf4c6302d00a2bcacf0d471d47ed101a7965ea7c111f3cd`。

## 本地冻结记录与生产入口

- [pose_assessment.json](<../findings-x-7bxu-a-adp-pose-p1-strict-gt/frozen_records/pose_assessment.json>)，SHA-256 `f2fe0e807ad163e7f6e11e651f737c8f11bbbb9bf847dd8404760e1ac42a2d4f`。
- [published_alternatives.json](<../findings-x-7bxu-a-adp-pose-p1-strict-gt/frozen_records/published_alternatives.json>)，SHA-256 `11bbb952e853acc7b059c5641b05b888e180f54176d298251a9c9cf389b010e0`。

[单页科学声明](<scene.json>)保存本页显示的原件位置、对象与取景。[重建程序](<../findings-x-5wj9-a179-strict-ca2/native_tools/rebuild.py>)读取此声明并调用论文仓库的 ChimeraX 启动器。服务器原件按 `D:/AdaLigand_LigandFinding/server` 镜像，可用 `LIGANDSEEK_SOURCE_MIRROR` 指定另一份镜像。

## 出版产物及重开检查

- [view.cxs](<../../../../Chimera/BACKUP/X/7BXU/findings-x-7bxu-a-atp-pose-p1-strict-ca2/view.cxs>)，SHA-256 `d19798c7bb8cb5e193a2e3c5c0a7cdb4510b336a93de1dd657ac303f773fb504`。
- [view.png](<../../../../Chimera/BACKUP/X/7BXU/findings-x-7bxu-a-atp-pose-p1-strict-ca2/view.png>)，SHA-256 `c40f989bd215b5f02be4b78b0e5d0ab2d5ec3b84642ebb1ba2e8e34ed33bf9c9`。

[独立进程重开凭据](<reopen.json>)记录图像尺寸、会话对象数，以及原图和重开图缩至 128 × 96 后的通道平均绝对差（0–255）。

## 本地同文的实验说明

服务器上的原始说明在本地逐字节保存。[7BXU-CLC7核苷酸与脂质样位点](<../../../../../追溯文档/source/Findings/7BXU/7BXU-CLC7核苷酸与脂质样位点.md>)。
