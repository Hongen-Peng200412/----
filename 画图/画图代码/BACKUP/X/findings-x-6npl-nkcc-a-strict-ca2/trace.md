# findings-x-6npl-nkcc-a-strict-ca2

本页考察 6NPL 的A 链胞质核苷酸口袋。LigandSeek 用 CryoAtom2 受体（CA2）搜索整张图。斑马鱼 NKCC1 胞质口袋的预测与 ADP 参照重合，交集占预测的 57.4%、占参照的 83.2%。B 链参照为作者在同图的 ADP 假设，A 链参照由二聚体对应关系转移。独立人源 NKCC1 结构 9C0E 的 ATP 经局部配准也落入相应口袋。两个拷贝位于同一张图，现有证据无法确定 6NPL 中是 ATP、ADP 还是部分占有。

## 实验和参照

本页使用 6NPL 的 A cytosolic nucleotide pocket，实验条件为 strict-ca2，比较参照为 EMERALD-ID same-map ADP and human NKCC1 9C0E ATP。

## 服务器原始追溯与计算文件

- `/storage/penghongen/LigandSeek/ligand_finding_v1/figures/6npl/scientific_analysis/trace.md`，SHA-256 `e16626883bec5c2dcb9cf9ea54988727d11bcc6b664fa88e68f775ffe61fbbd3`。
- `/storage/penghongen/LigandSeek/ligand_finding_v1/inputs/6npl/experiment.map.gz`，SHA-256 `d7ca6615ad6d12cbf748e53d0e179db55210b70fe4a929d26d64e5842ec5bca4`。
- `/storage/penghongen/LigandSeek/ligand_finding_v1/experiments/6npl/strict/ca2/attempts/489825-dFGT07OH/prepared/receptor.cif`，SHA-256 `a2ebe7675d3f13ca46fa205200c0d0ff61530457f02148095b9e911794e0e64d`。
- `/storage/penghongen/LigandSeek/ligand_finding_v1/experiments/6npl/strict/ca2/attempts/489825-dFGT07OH/predictions/find/blobs/F2_blobs.npz`，SHA-256 `06b706eafc6ddc2074439e361f21f7d68368e5394ba5a2764258cc6b0a8da424`。

## 本地冻结记录与生产入口

- [same_transporter_evidence.json](<../findings-x-6npl-a-human-atp-p1-strict-ca2/frozen_records/same_transporter_evidence.json>)，SHA-256 `f0e5cc7c6795d592eab3df6e555208752e9ffc1afae3c5e5ce7329b69790693a`。
- [科学分析.md](<../findings-x-6npl-a-human-atp-p1-strict-ca2/frozen_records/科学分析.md>)，SHA-256 `650432f490bc79add40828946e148cb7045bbde2c2b34ae063d35a08b0276e87`。

[单页科学声明](<archived-scene.json>)保存本页显示的原件位置、对象与取景。[重建程序](<../findings-x-5wj9-a179-strict-ca2/native_tools/rebuild.py>)读取此声明并调用论文仓库的 ChimeraX 启动器。服务器原件按 `D:/AdaLigand_LigandFinding/server` 镜像，可用 `LIGANDSEEK_SOURCE_MIRROR` 指定另一份镜像。

## 出版产物及重开检查

- [A-ca2.cxs](<../../../../Chimera/BACKUP/X/Native/6NPL/A-ca2.cxs>)，SHA-256 `fb1fe8b0be5d76aecfc9864208dbe03e16a6f7b5b8a3a03c65aa495f3a110b25`。
- [A-ca2.png](<../../../../Chimera/BACKUP/X/Native/6NPL/A-ca2.png>)，SHA-256 `4c865bcbec37265a40277630f2633f04ea8d864bcc6503918cceec16f21872a0`。

[独立进程重开凭据](<reopen.json>)记录图像尺寸、会话对象数，以及原图和重开图缩至 128 × 96 后的通道平均绝对差（0–255）。

## 本地同文的实验说明

服务器上的原始说明在本地逐字节保存。[6NPL-胞质核苷酸与膜内磷脂](<../../../../../追溯文档/source/Findings/6NPL/6NPL-胞质核苷酸与膜内磷脂.md>)。
