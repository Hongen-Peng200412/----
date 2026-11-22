# findings-x-6npl-b-author-adp-p5-strict-gt

本页考察 6NPL 的B 链 ADP 口袋。LigandSeek 用早版去配体受体（GT）搜索整张图。将同图的 EMERALD-ID ADP 模型与整图路线自动选中的 ADP 比较。橙色为实际送交的第 5 名姿态（SDF 样本 22），蓝色为上述参照。以整分子全部重原子在目标地图固定坐标系进行对称等价比较，RMSD 为 0.901 Å，小于 2 Å。首选按模型排名，前五最近姿态的选择用到了参照。几何相近仍不足以证明本样品的化学身份和占有率。

## 实验和参照

本页使用 6NPL 的 B ADP，实验条件为 strict-gt，比较参照为 EMERALD-ID same-map ADP。

## 服务器原始追溯与计算文件

- `/storage/penghongen/LigandSeek/ligand_finding_v1/figures/6npl/scientific_analysis/trace.md`，SHA-256 `e16626883bec5c2dcb9cf9ea54988727d11bcc6b664fa88e68f775ffe61fbbd3`。
- `/storage/penghongen/LigandSeek/ligand_finding_v1/inputs/6npl/experiment.map.gz`，SHA-256 `d7ca6615ad6d12cbf748e53d0e179db55210b70fe4a929d26d64e5842ec5bca4`。
- `/storage/penghongen/LigandSeek/ligand_finding_v1/experiments/6npl/strict/gt/attempts/489825-fx9Eg7AB/prepared/receptor.cif`，SHA-256 `39bf34b66a8a3825c174f33d2621431e7c9065a7fe26d21dbe4d7d47c3add519`。
- `/storage/penghongen/LigandSeek/ligand_finding_v1/experiments/6npl/strict/gt/attempts/489825-fx9Eg7AB/predictions/find/blobs/F2_blobs.npz`，SHA-256 `e234ec955544ff339d7dd0f6b55789c9c12023bdf0dded42a882f34aadf6635f`。
- `/storage/penghongen/LigandSeek/ligand_finding_v1/experiments/6npl/strict/gt/attempts/489825-fx9Eg7AB/predictions/find/inputs/density/6npl/exp.npz`，SHA-256 `aa4ebda39d8b6ba8e6821324b46840a78dbfbc9a6baf8bce95819c6065f3f79c`。
- `/storage/penghongen/LigandSeek/ligand_finding_v1/experiments/6npl/strict/gt/attempts/489825-fx9Eg7AB/predictions/match.json`，SHA-256 `b70f6120552a646f2f1e66ed372a2c44ace461362d9471fca85214a69a22c28b`。
- `/storage/penghongen/LigandSeek/ligand_finding_v1/experiments/6npl/strict/gt/attempts/489825-fx9Eg7AB/predictions/build/0/poses.sdf`，SHA-256 `5b8cc9fe164c57c1b7255877f5aa75ffba5b45249249236430b85f3c7aeb5403`。
- `/storage/penghongen/LigandSeek/ligand_finding_v1/experiments/6npl/strict/gt/attempts/489825-fx9Eg7AB/predictions/build/0/ranking.json`，SHA-256 `112a535e7b33016cafb57931a13f263dc833ca26382ffc207e3748dfcff12c04`。

## 本地冻结记录与生产入口

- [pose_assessment.json](<../findings-x-6npl-a-human-atp-p1-strict-ca2/frozen_records/pose_assessment.json>)，SHA-256 `266411dd63d63c30e20c55759b0fb5c2f8460a37cb6ce0182a8b382554db9ebe`。
- [published_alternatives.json](<../findings-x-6npl-a-human-atp-p1-strict-ca2/frozen_records/published_alternatives.json>)，SHA-256 `46ee0d9df730a5249620a0c3a6165edabd1c80d86f8537b0fd015d17e8158be7`。

[单页科学声明](<scene.json>)保存本页显示的原件位置、对象与取景。[重建程序](<../findings-x-5wj9-a179-strict-ca2/native_tools/rebuild.py>)读取此声明并调用论文仓库的 ChimeraX 启动器。服务器原件按 `D:/AdaLigand_LigandFinding/server` 镜像，可用 `LIGANDSEEK_SOURCE_MIRROR` 指定另一份镜像。

## 出版产物及重开检查

- [view.cxs](<../../../../Chimera/BACKUP/X/6NPL/findings-x-6npl-b-author-adp-p5-strict-gt/view.cxs>)，SHA-256 `a2ee52e8cec721fc88df767f4a1a8bc8b90ab9a56de0fdb7530324ae9750312d`。
- [view.png](<../../../../Chimera/BACKUP/X/6NPL/findings-x-6npl-b-author-adp-p5-strict-gt/view.png>)，SHA-256 `08178bb7d0fff8f40d019867f479c4a3920f35d1e0f5ccc329b387b8f02da8c6`。

[独立进程重开凭据](<reopen.json>)记录图像尺寸、会话对象数，以及原图和重开图缩至 128 × 96 后的通道平均绝对差（0–255）。

## 本地同文的实验说明

服务器上的原始说明在本地逐字节保存。[6NPL-胞质核苷酸与膜内磷脂](<../../../../../追溯文档/source/Findings/6NPL/6NPL-胞质核苷酸与膜内磷脂.md>)。
