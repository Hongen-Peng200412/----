# findings-x-6voh-d601-identity-match-only-ca2

本页考察 6VOH 的D 链 601 位核苷酸。实验提供早版配体中心，用 CryoAtom2 受体（CA2）评估候选身份。原沉积在这里建为 ATP。蓝色为这个拷贝的沉积 ATP。作者替代坐标仅针对 A 链，本页用于比较同重建中的另一个口袋。在 ADP、ATP 同时参加匹配时，ADP 以 2.906 分优势排首。同批颗粒的聚焦重建 6VOI 沉积 ATP，这个结果允许部分占有和不同磷酸状态。

## 实验和参照

本页使用 6VOH 的 D601 nucleotide，实验条件为 match-only-ca2，比较参照为 EMERALD-ID same-map alternative at chain A; deposited ATP。

## 服务器原始追溯与计算文件

- `/storage/penghongen/LigandSeek/ligand_finding_v1/figures/6voh/scientific_analysis/trace.md`，SHA-256 `f874261e43a3d931be56d2f6a2e204530b3cf4b35b3618355e6eda8fad486648`。
- `/storage/penghongen/LigandSeek/ligand_finding_v1/inputs/6voh/experiment.map.gz`，SHA-256 `6def5ae717898f02d13cefe292dc1a402549dd7989627cad7e29fd1d878f1cbb`。
- `/storage/penghongen/LigandSeek/ligand_finding_v1/experiments/6voh/match-only-union/ca2/attempts/489825-n83W0OC0/prepared/receptor.cif`，SHA-256 `9b710344af1bf185fee3008ef34f0b82ff4d769060b957fe30c220b1a6d6b61d`。
- `/storage/penghongen/LigandSeek/ligand_finding_v1/inputs/6voh/external_reference.json`，SHA-256 `4db5d8c5e6519682e6d573320e82a2f0dbadb8628c6796632cbc453af550e1e4`。
- `/storage/penghongen/LigandSeek/ligand_finding_v1/experiments/6voh/match-only-union/ca2/attempts/489825-n83W0OC0/density_only-106/nxu/6voh/1.json`，SHA-256 `684e3a41b9fa5b2f0d48ae432ac27796595f782690b96279bd06a3000d3107c0`。

## 本地冻结记录与生产入口

- [identity_comparison.json](<../findings-x-6voh-a601-identity-match-only-gt/frozen_records/identity_comparison.json>)，SHA-256 `16ab4f7abbe05129894c9d69b33bd2a6910f60eaf7b6283edd6233da4f62cdd3`。

[单页科学声明](<scene.json>)保存本页显示的原件位置、对象与取景。[重建程序](<../findings-x-5wj9-a179-strict-ca2/native_tools/rebuild.py>)读取此声明并调用论文仓库的 ChimeraX 启动器。服务器原件按 `D:/AdaLigand_LigandFinding/server` 镜像，可用 `LIGANDSEEK_SOURCE_MIRROR` 指定另一份镜像。

## 出版产物及重开检查

- [view.cxs](<../../../../Chimera/BACKUP/X/6VOH/findings-x-6voh-d601-identity-match-only-ca2/view.cxs>)，SHA-256 `9894104da3072c6ff1a40300ab8485a9bd0db76234d2262ac6684a0c4041d1d0`。
- [view.png](<../../../../Chimera/BACKUP/X/6VOH/findings-x-6voh-d601-identity-match-only-ca2/view.png>)，SHA-256 `b3a45852d6cc0f5705b4ead5fcf21f38624c5bb7fe63e30ecf5de2122aa0db1d`。

[独立进程重开凭据](<reopen.json>)记录图像尺寸、会话对象数，以及原图和重开图缩至 128 × 96 后的通道平均绝对差（0–255）。

## D601 旧中心 Match 的受体验证

本页的 CryoAtom2 受体取自 D601 旧中心 Match 实际尝试 489825-n83W0OC0。会话对象 #1 保存整份受体，#2 保存该受体在 D601 附近的 662 个原子，#3 显示局部实验密度，#5 显示早版沉积 ATP。冻结清单为 `C:/Users/15919/Desktop/_codex_worktrees/LigandSeek-ligand-finding/Findings/受体与模拟密度来源.json` 中的 `6voh/match-only-union/ca2`。本地镜像的完整受体 SHA-256 为 `9b710344af1bf185fee3008ef34f0b82ff4d769060b957fe30c220b1a6d6b61d`，与冻结记录相同。该条件的模拟图输入另有独立存档，页内显示的是实验图。

两个独立 ChimeraX 进程均从修正后的声明重建了分镜。正式会话在第三个进程重开，验证结果见 [reopen.json](reopen.json)。全受体 38529 个原子的坐标与冻结受体比较，最大坐标分量差为 0.000015 Å；口袋和参照 ATP 也分别与实际输入逐原子相符。局部实验密度的网格值逐体素相同。

## 本地同文的实验说明

服务器上的原始说明在本地逐字节保存。[6VOH-旧中心匹配与磷酸端](<../../../../../追溯文档/source/Findings/6VOH/6VOH-旧中心匹配与磷酸端.md>)。
