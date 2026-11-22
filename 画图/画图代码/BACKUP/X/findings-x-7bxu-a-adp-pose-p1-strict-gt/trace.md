# findings-x-7bxu-a-adp-pose-p1-strict-gt

本页考察 7BXU 的A 链 ADP 口袋。LigandSeek 用早版去配体受体（GT）搜索整张图。EMERALD-ID 在 7BXU 同一张图上提出 ADP。此处比较 LigandSeek 从整图选出 ADP 并建模的结果。橙色为实际送交的第 1 名姿态（SDF 样本 2），蓝色为上述参照。以整分子全部重原子在目标地图固定坐标系进行对称等价比较，RMSD 为 1.320 Å，小于 2 Å。首选按模型排名，前五最近姿态的选择用到了参照。几何相近仍不足以证明本样品的化学身份和占有率。 该首选的核糖 C3′ 为 R，化学组分字典（CCD）在这个中心给出 S。

## 实验和参照

本页使用 7BXU 的 A ADP，实验条件为 strict-gt，比较参照为 EMERALD-ID same-map ADP。

## 服务器原始追溯与计算文件

- `/storage/penghongen/LigandSeek/ligand_finding_v1/figures/7bxu/scientific_analysis/trace.md`，SHA-256 `e9d1c8899a3ee841557e4b81e6529d35a09a1b30f38f43e2a61c50527eaecd7d`。
- `/storage/penghongen/LigandSeek/ligand_finding_v1/inputs/7bxu/experiment.map.gz`，SHA-256 `40b19c569d3cf574cccec10aec2dffc05da8c767b314b72c52764b008b805d0d`。
- `/storage/penghongen/LigandSeek/ligand_finding_v1/experiments/7bxu/strict/gt/attempts/489825-Jtr4aLlL/prepared/receptor.cif`，SHA-256 `35ea216eff9a2736eaa74dab7d2123de2808521b0961dd459a1339f2ebaf9335`。
- `/storage/penghongen/LigandSeek/ligand_finding_v1/experiments/7bxu/strict/gt/attempts/489825-Jtr4aLlL/predictions/find/blobs/F2_blobs.npz`，SHA-256 `11b283b1461f8474814cdfb83827b59db2751c09ee2b0f77cfa44d7108172740`。
- `/storage/penghongen/LigandSeek/ligand_finding_v1/experiments/7bxu/strict/gt/attempts/489825-Jtr4aLlL/predictions/find/inputs/density/7bxu/exp.npz`，SHA-256 `927a6905f072e67c2e1a2a85ec4829a68f76d490d454b1866ebc97ca14a94c72`。
- `/storage/penghongen/LigandSeek/ligand_finding_v1/experiments/7bxu/strict/gt/attempts/489825-Jtr4aLlL/predictions/match.json`，SHA-256 `0477a9f790be4e02485c915fb68e625300825d6b4b4aa6b8a12b1e6a74706c73`。
- `/storage/penghongen/LigandSeek/ligand_finding_v1/experiments/7bxu/strict/gt/attempts/489825-Jtr4aLlL/predictions/build/0/poses.sdf`，SHA-256 `37e3dd9793af23f338cb6f8ebce7d0aa6185a98bf66a7423910772b7b79cdcc7`。
- `/storage/penghongen/LigandSeek/ligand_finding_v1/experiments/7bxu/strict/gt/attempts/489825-Jtr4aLlL/predictions/build/0/ranking.json`，SHA-256 `c346536219573e7cbb493f174881b8159cba37e58955699dbf0311c8b87c224b`。

## 本地冻结记录与生产入口

- [pose_assessment.json](<frozen_records/pose_assessment.json>)，SHA-256 `f2fe0e807ad163e7f6e11e651f737c8f11bbbb9bf847dd8404760e1ac42a2d4f`。
- [published_alternatives.json](<frozen_records/published_alternatives.json>)，SHA-256 `11bbb952e853acc7b059c5641b05b888e180f54176d298251a9c9cf389b010e0`。

[单页科学声明](<scene.json>)保存本页显示的原件位置、对象与取景。[重建程序](<../findings-x-5wj9-a179-strict-ca2/native_tools/rebuild.py>)读取此声明并调用论文仓库的 ChimeraX 启动器。服务器原件按 `D:/AdaLigand_LigandFinding/server` 镜像，可用 `LIGANDSEEK_SOURCE_MIRROR` 指定另一份镜像。

## 出版产物及重开检查

- [view.cxs](<../../../../Chimera/BACKUP/X/7BXU/findings-x-7bxu-a-adp-pose-p1-strict-gt/view.cxs>)，SHA-256 `7acb2f44fca40da635ecff81803965a4be4803309d2ff56bcebb005da5d8a9a6`。
- [view.png](<../../../../Chimera/BACKUP/X/7BXU/findings-x-7bxu-a-adp-pose-p1-strict-gt/view.png>)，SHA-256 `253f93879e6381d9561a5e25314d54095724d657e5f93bcedd5a44ac22a5e992`。

[独立进程重开凭据](<reopen.json>)记录图像尺寸、会话对象数，以及原图和重开图缩至 128 × 96 后的通道平均绝对差（0–255）。

## 本地同文的实验说明

服务器上的原始说明在本地逐字节保存。[7BXU-CLC7核苷酸与脂质样位点](<../../../../../追溯文档/source/Findings/7BXU/7BXU-CLC7核苷酸与脂质样位点.md>)。

历史说明中的相对路径按实验工作树解析，完整上下文见[科学分析.md](<C:/Users/15919/Desktop/_codex_worktrees/LigandSeek-ligand-finding/Findings/cases/7bxu/科学分析.md>)。
