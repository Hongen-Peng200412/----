# findings-x-6nf4-outer-a-strict-ca2

本页考察 6NF4 的A 链二聚体界面边缘。LigandSeek 用 CryoAtom2 受体（CA2）搜索整张图。低于默认阈值的候选区域 3 排第 4。它覆盖该侧 39 体素及 29 体素的两处实验密度连通成分，最高分候选为磷脂酰乙醇胺（PEE）。LipIDens 报告附近有弯折脂质样密度，但未公布可将第 3 号分支和其他分支唯一对应的坐标。该结果只表明候选区域与未建模密度有交叠。

## 实验和参照

本页使用 6NF4 的 A peripheral interface，实验条件为 strict-ca2，比较参照为 EMD-9360; protein-excluded interfacial density。

## 服务器原始追溯与计算文件

- `/storage/penghongen/LigandSeek/ligand_finding_v1/figures/6nf4/scientific_analysis/科学分析.md`，SHA-256 `2d1031f429523dbc04789aeda05a1de10ef265a0405d91786b6876496fd43699`。
- `/storage/penghongen/LigandSeek/ligand_finding_v1/inputs/6nf4/experiment.map.gz`，SHA-256 `87c04105d8b48e3972a5493c687029a06fcb631d834a1366197f0f320d64148c`。
- `/storage/penghongen/LigandSeek/ligand_finding_v1/experiments/6nf4/strict/ca2/attempts/487453-zPDyqTB4/predictions/find/blobs/F2_blobs.npz`，SHA-256 `d5cb557774f60ac73a0ba9fe449a19ccaee63d7c136a666fc14e21f66051fd58`。
- `/storage/penghongen/LigandSeek/ligand_finding_v1/experiments/6nf4/strict/ca2/attempts/487453-zPDyqTB4/predictions/find/inputs/density/6nf4/exp.npz`，SHA-256 `5ef2066ec3a65095e047c73a272ce1350622b655c0e32665ab5d85ffc7885d6e`。
- `/storage/penghongen/LigandSeek/ligand_finding_v1/experiments/6nf4/strict/ca2/attempts/487453-zPDyqTB4/predictions/match.json`，SHA-256 `21baa731529258224e4026e59490562e915d27a01c133a3c106319ef0dc5a0e1`。
- `/storage/penghongen/LigandSeek/ligand_finding_v1/inputs/6nf4/old.cif`，SHA-256 `315d6244b8b239ae131e3ee71645839d1dadd2dd677f19dcb4208f1ef652aba7`。

## 本地冻结记录与生产入口

- [界面原图成分与全图预测.json](<frozen_records/界面原图成分与全图预测.json>)，SHA-256 `163f9394f74c1270709e74aeb157c38ae042ee8fac8137580399e553e85d83a2`。
- [界面密度与两种受体.md](<frozen_records/界面密度与两种受体.md>)，SHA-256 `a74795abda986113e30c6f673d962d9f830b52c65d196664c4f3315fa345efe9`。

[单页科学声明](<scene.json>)保存本页显示的原件位置、对象与取景。[重建程序](<../findings-x-5wj9-a179-strict-ca2/native_tools/rebuild.py>)读取此声明并调用论文仓库的 ChimeraX 启动器。服务器原件按 `D:/AdaLigand_LigandFinding/server` 镜像，可用 `LIGANDSEEK_SOURCE_MIRROR` 指定另一份镜像。

## 出版产物及重开检查

- [view.cxs](<../../../../Chimera/BACKUP/X/6NF4/findings-x-6nf4-outer-a-strict-ca2/view.cxs>)，SHA-256 `ce1605cb749876eaa6458dbb33f6c0ab2586faad4e304243d668264eb35bd22a`。
- [view.png](<../../../../Chimera/BACKUP/X/6NF4/findings-x-6nf4-outer-a-strict-ca2/view.png>)，SHA-256 `744239cf9234d3a7d7696fff72f8099642ad78e2e3f9888c177f911f6ba0c516`。

[独立进程重开凭据](<reopen.json>)记录图像尺寸、会话对象数，以及原图和重开图缩至 128 × 96 后的通道平均绝对差（0–255）。

## 本地同文的实验说明

服务器上的原始说明在本地逐字节保存。[6NF4-界面密度的科学说明](<../../../../../追溯文档/source/Findings/6NF4/6NF4-界面密度的科学说明.md>)。

历史说明中的相对路径按实验工作树解析，完整上下文见[界面密度与两种受体.md](<C:/Users/15919/Desktop/_codex_worktrees/LigandSeek-ligand-finding/Findings/cases/6nf4/界面密度与两种受体.md>)。
