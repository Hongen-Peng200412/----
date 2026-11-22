# findings-x-6npl-a-human-atp-p1-strict-ca2

本页考察 6NPL 的A 链 ATP 口袋。LigandSeek 用 CryoAtom2 受体（CA2）搜索整张图。独立制备的人源 NKCC1（9C0E）含 ATP。以局部受体 Cα 配准到斑马鱼 6NPL 的对应胞质口袋，再比较 LigandSeek 实际选出的 ATP。橙色为实际送交的第 1 名姿态（SDF 样本 9），蓝色为上述参照。以整分子全部重原子在目标地图固定坐标系进行对称等价比较，RMSD 为 2.235 Å，介于 2 和 3 Å。该姿态是模型首选，也是原排名前五中距参照最近的姿态，两者共用本页。几何相近仍不足以证明本样品的化学身份和占有率。

## 实验和参照

本页使用 6NPL 的 A ATP，实验条件为 strict-ca2，比较参照为 9C0E ATP from independent human NKCC1。

## 服务器原始追溯与计算文件

- `/storage/penghongen/LigandSeek/ligand_finding_v1/figures/6npl/scientific_analysis/trace.md`，SHA-256 `e16626883bec5c2dcb9cf9ea54988727d11bcc6b664fa88e68f775ffe61fbbd3`。
- `/storage/penghongen/LigandSeek/ligand_finding_v1/inputs/6npl/experiment.map.gz`，SHA-256 `d7ca6615ad6d12cbf748e53d0e179db55210b70fe4a929d26d64e5842ec5bca4`。
- `/storage/penghongen/LigandSeek/ligand_finding_v1/experiments/6npl/strict/ca2/attempts/489825-dFGT07OH/prepared/receptor.cif`，SHA-256 `a2ebe7675d3f13ca46fa205200c0d0ff61530457f02148095b9e911794e0e64d`。
- `/storage/penghongen/LigandSeek/ligand_finding_v1/experiments/6npl/strict/ca2/attempts/489825-dFGT07OH/predictions/find/blobs/F2_blobs.npz`，SHA-256 `06b706eafc6ddc2074439e361f21f7d68368e5394ba5a2764258cc6b0a8da424`。
- `/storage/penghongen/LigandSeek/ligand_finding_v1/experiments/6npl/strict/ca2/attempts/489825-dFGT07OH/predictions/find/inputs/density/6npl/exp.npz`，SHA-256 `aa4ebda39d8b6ba8e6821324b46840a78dbfbc9a6baf8bce95819c6065f3f79c`。
- `/storage/penghongen/LigandSeek/ligand_finding_v1/experiments/6npl/strict/ca2/attempts/489825-dFGT07OH/predictions/match.json`，SHA-256 `3924f723bbee99bddaa03a0893b7af34be698286ef247d2d7ceb55c510467f34`。
- `/storage/penghongen/LigandSeek/ligand_finding_v1/experiments/6npl/strict/ca2/attempts/489825-dFGT07OH/predictions/build/1/poses.sdf`，SHA-256 `63fc8643e3746acd6c99e486b1400ff2247043a415572e575f7e3313ae185a17`。
- `/storage/penghongen/LigandSeek/ligand_finding_v1/experiments/6npl/strict/ca2/attempts/489825-dFGT07OH/predictions/build/1/ranking.json`，SHA-256 `65a36859686270e0b992975b0f395f5f6467df522f145a75d72450c613eb8054`。

## 本地冻结记录与生产入口

- [same_transporter_evidence.json](<frozen_records/same_transporter_evidence.json>)，SHA-256 `f0e5cc7c6795d592eab3df6e555208752e9ffc1afae3c5e5ce7329b69790693a`。
- [pose_assessment.json](<frozen_records/pose_assessment.json>)，SHA-256 `266411dd63d63c30e20c55759b0fb5c2f8460a37cb6ce0182a8b382554db9ebe`。

[单页科学声明](<scene.json>)保存本页显示的原件位置、对象与取景。[重建程序](<../findings-x-5wj9-a179-strict-ca2/native_tools/rebuild.py>)读取此声明并调用论文仓库的 ChimeraX 启动器。服务器原件按 `D:/AdaLigand_LigandFinding/server` 镜像，可用 `LIGANDSEEK_SOURCE_MIRROR` 指定另一份镜像。

## 出版产物及重开检查

- [view.cxs](<../../../../Chimera/BACKUP/X/6NPL/findings-x-6npl-a-human-atp-p1-strict-ca2/view.cxs>)，SHA-256 `5c38a62459738e5419d1137b8d43486eb639df1656c5726a95e5f9e5e89783ec`。
- [view.png](<../../../../Chimera/BACKUP/X/6NPL/findings-x-6npl-a-human-atp-p1-strict-ca2/view.png>)，SHA-256 `6e3cb6a538f4fd03c6890584e971e5351d4dc9534e42ee442d487eb148e4789b`。

[独立进程重开凭据](<reopen.json>)记录图像尺寸、会话对象数，以及原图和重开图缩至 128 × 96 后的通道平均绝对差（0–255）。

## 本地同文的实验说明

服务器上的原始说明在本地逐字节保存。[6NPL-胞质核苷酸与膜内磷脂](<../../../../../追溯文档/source/Findings/6NPL/6NPL-胞质核苷酸与膜内磷脂.md>)。

历史说明中的相对路径按实验工作树解析，完整上下文见[科学分析.md](<C:/Users/15919/Desktop/_codex_worktrees/LigandSeek-ligand-finding/Findings/cases/6npl/科学分析.md>)。
