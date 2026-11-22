# findings-x-6npl-a-human-atp-p5-strict-gt

本页考察 6NPL 的A 链 ATP 口袋。LigandSeek 用早版去配体受体（GT）搜索整张图。独立制备的人源 NKCC1（9C0E）含 ATP。以局部受体 Cα 配准到斑马鱼 6NPL 的对应胞质口袋，再比较 LigandSeek 实际选出的 ATP。橙色为实际送交的第 5 名姿态（SDF 样本 11），蓝色为上述参照。以整分子全部重原子在目标地图固定坐标系进行对称等价比较，RMSD 为 2.236 Å，介于 2 和 3 Å。首选按模型排名，前五最近姿态的选择用到了参照。几何相近仍不足以证明本样品的化学身份和占有率。

## 实验和参照

本页使用 6NPL 的 A ATP，实验条件为 strict-gt，比较参照为 9C0E ATP from independent human NKCC1。

## 服务器原始追溯与计算文件

- `/storage/penghongen/LigandSeek/ligand_finding_v1/figures/6npl/scientific_analysis/trace.md`，SHA-256 `e16626883bec5c2dcb9cf9ea54988727d11bcc6b664fa88e68f775ffe61fbbd3`。
- `/storage/penghongen/LigandSeek/ligand_finding_v1/inputs/6npl/experiment.map.gz`，SHA-256 `d7ca6615ad6d12cbf748e53d0e179db55210b70fe4a929d26d64e5842ec5bca4`。
- `/storage/penghongen/LigandSeek/ligand_finding_v1/experiments/6npl/strict/gt/attempts/489825-fx9Eg7AB/prepared/receptor.cif`，SHA-256 `39bf34b66a8a3825c174f33d2621431e7c9065a7fe26d21dbe4d7d47c3add519`。
- `/storage/penghongen/LigandSeek/ligand_finding_v1/experiments/6npl/strict/gt/attempts/489825-fx9Eg7AB/predictions/find/blobs/F2_blobs.npz`，SHA-256 `e234ec955544ff339d7dd0f6b55789c9c12023bdf0dded42a882f34aadf6635f`。
- `/storage/penghongen/LigandSeek/ligand_finding_v1/experiments/6npl/strict/gt/attempts/489825-fx9Eg7AB/predictions/find/inputs/density/6npl/exp.npz`，SHA-256 `aa4ebda39d8b6ba8e6821324b46840a78dbfbc9a6baf8bce95819c6065f3f79c`。
- `/storage/penghongen/LigandSeek/ligand_finding_v1/experiments/6npl/strict/gt/attempts/489825-fx9Eg7AB/predictions/match.json`，SHA-256 `b70f6120552a646f2f1e66ed372a2c44ace461362d9471fca85214a69a22c28b`。
- `/storage/penghongen/LigandSeek/ligand_finding_v1/experiments/6npl/strict/gt/attempts/489825-fx9Eg7AB/predictions/build/1/poses.sdf`，SHA-256 `2f83870e773b2fadd07f39e4cdcae07fd3ac1d42140cd3e1489472fb1007cd10`。
- `/storage/penghongen/LigandSeek/ligand_finding_v1/experiments/6npl/strict/gt/attempts/489825-fx9Eg7AB/predictions/build/1/ranking.json`，SHA-256 `9ae6ce59fd63ff85da9d22c0cb61eead09e7bbe0de1825154b4991735ed05b75`。

## 本地冻结记录与生产入口

- [same_transporter_evidence.json](<../findings-x-6npl-a-human-atp-p1-strict-ca2/frozen_records/same_transporter_evidence.json>)，SHA-256 `f0e5cc7c6795d592eab3df6e555208752e9ffc1afae3c5e5ce7329b69790693a`。
- [pose_assessment.json](<../findings-x-6npl-a-human-atp-p1-strict-ca2/frozen_records/pose_assessment.json>)，SHA-256 `266411dd63d63c30e20c55759b0fb5c2f8460a37cb6ce0182a8b382554db9ebe`。

[单页科学声明](<scene.json>)保存本页显示的原件位置、对象与取景。[重建程序](<../findings-x-5wj9-a179-strict-ca2/native_tools/rebuild.py>)读取此声明并调用论文仓库的 ChimeraX 启动器。服务器原件按 `D:/AdaLigand_LigandFinding/server` 镜像，可用 `LIGANDSEEK_SOURCE_MIRROR` 指定另一份镜像。

## 出版产物及重开检查

- [view.cxs](<../../../../Chimera/BACKUP/X/6NPL/findings-x-6npl-a-human-atp-p5-strict-gt/view.cxs>)，SHA-256 `8b631a21d4168cdc1d9ec776bb74e8120942590dac7b4ea28973506141863af6`。
- [view.png](<../../../../Chimera/BACKUP/X/6NPL/findings-x-6npl-a-human-atp-p5-strict-gt/view.png>)，SHA-256 `69e5494e9f40a01476f7456ab212261af7203ac75efa19d46df2d9c719957b27`。

[独立进程重开凭据](<reopen.json>)记录图像尺寸、会话对象数，以及原图和重开图缩至 128 × 96 后的通道平均绝对差（0–255）。

## 本地同文的实验说明

服务器上的原始说明在本地逐字节保存。[6NPL-胞质核苷酸与膜内磷脂](<../../../../../追溯文档/source/Findings/6NPL/6NPL-胞质核苷酸与膜内磷脂.md>)。
