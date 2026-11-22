# findings-x-6npl-nkcc-b-strict-gt

本页考察 6NPL 的B 链胞质核苷酸口袋。LigandSeek 用早版去配体受体（GT）搜索整张图。斑马鱼 NKCC1 胞质口袋的预测与 ADP 参照重合，交集占预测的 62.7%、占参照的 86.6%。B 链参照为作者在同图的 ADP 假设，A 链参照由二聚体对应关系转移。独立人源 NKCC1 结构 9C0E 的 ATP 经局部配准也落入相应口袋。两个拷贝位于同一张图，现有证据无法确定 6NPL 中是 ATP、ADP 还是部分占有。

## 实验和参照

本页使用 6NPL 的 B cytosolic nucleotide pocket，实验条件为 strict-gt，比较参照为 EMERALD-ID same-map ADP and human NKCC1 9C0E ATP。

## 服务器原始追溯与计算文件

- `/storage/penghongen/LigandSeek/ligand_finding_v1/figures/6npl/scientific_analysis/trace.md`，SHA-256 `e16626883bec5c2dcb9cf9ea54988727d11bcc6b664fa88e68f775ffe61fbbd3`。
- `/storage/penghongen/LigandSeek/ligand_finding_v1/inputs/6npl/experiment.map.gz`，SHA-256 `d7ca6615ad6d12cbf748e53d0e179db55210b70fe4a929d26d64e5842ec5bca4`。
- `/storage/penghongen/LigandSeek/ligand_finding_v1/experiments/6npl/strict/gt/attempts/489825-fx9Eg7AB/prepared/receptor.cif`，SHA-256 `39bf34b66a8a3825c174f33d2621431e7c9065a7fe26d21dbe4d7d47c3add519`。
- `/storage/penghongen/LigandSeek/ligand_finding_v1/experiments/6npl/strict/gt/attempts/489825-fx9Eg7AB/predictions/find/blobs/F2_blobs.npz`，SHA-256 `e234ec955544ff339d7dd0f6b55789c9c12023bdf0dded42a882f34aadf6635f`。

## 本地冻结记录与生产入口

- [same_transporter_evidence.json](<../findings-x-6npl-a-human-atp-p1-strict-ca2/frozen_records/same_transporter_evidence.json>)，SHA-256 `f0e5cc7c6795d592eab3df6e555208752e9ffc1afae3c5e5ce7329b69790693a`。
- [科学分析.md](<../findings-x-6npl-a-human-atp-p1-strict-ca2/frozen_records/科学分析.md>)，SHA-256 `650432f490bc79add40828946e148cb7045bbde2c2b34ae063d35a08b0276e87`。

[单页科学声明](<archived-scene.json>)保存本页显示的原件位置、对象与取景。[重建程序](<../findings-x-5wj9-a179-strict-ca2/native_tools/rebuild.py>)读取此声明并调用论文仓库的 ChimeraX 启动器。服务器原件按 `D:/AdaLigand_LigandFinding/server` 镜像，可用 `LIGANDSEEK_SOURCE_MIRROR` 指定另一份镜像。

## 出版产物及重开检查

- [B-gt.cxs](<../../../../Chimera/BACKUP/X/Native/6NPL/B-gt.cxs>)，SHA-256 `1e7a6696ec5849b7b864c4db6a2728f9a03f7fe7156140ec2a10c7acd7799d59`。
- [B-gt.png](<../../../../Chimera/BACKUP/X/Native/6NPL/B-gt.png>)，SHA-256 `22be4bd2374f93748a7338766fcbd8b18199feff96d5ae7160f44fc755e4678a`。

[独立进程重开凭据](<reopen.json>)记录图像尺寸、会话对象数，以及原图和重开图缩至 128 × 96 后的通道平均绝对差（0–255）。

## 本地同文的实验说明

服务器上的原始说明在本地逐字节保存。[6NPL-胞质核苷酸与膜内磷脂](<../../../../../追溯文档/source/Findings/6NPL/6NPL-胞质核苷酸与膜内磷脂.md>)。
