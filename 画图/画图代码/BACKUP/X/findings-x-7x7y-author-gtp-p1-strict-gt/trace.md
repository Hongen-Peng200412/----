# findings-x-7x7y-author-gtp-p1-strict-gt

本页考察 7X7Y 的作者区域 1 的 GTP 假说。LigandSeek 用早版去配体受体（GT）搜索整张图。原研究样品加入 ATP；EMERALD-ID 公开了 GTP 作为同图的另一种坐标解释。Match 在区域 1 首选 GTP。橙色为实际送交的第 1 名姿态（SDF 样本 24），蓝色为上述参照。以整分子全部重原子在目标地图固定坐标系进行对称等价比较，RMSD 为 2.129 Å，介于 2 和 3 Å。首选按模型排名，前五最近姿态的选择用到了参照。几何相近仍不足以证明本样品的化学身份和占有率。 首选姿态在核糖 C1′、C2′ 和 C3′ 三处与天然核糖构型相反，C4′ 一致。此页按原排名及距离收录。

## 实验和参照

本页使用 7X7Y 的 region 1 GTP，实验条件为 strict-gt，比较参照为 EMERALD-ID same-map GTP。

## 服务器原始追溯与计算文件

- `/storage/penghongen/LigandSeek/ligand_finding_v1/figures/7x7y/scientific_analysis/trace.md`，SHA-256 `a84374ea3ad2c85d1c2d466dce4b0894e48e3bba8dc3b939e2bffd1ed5cc7e7a`。
- `/storage/penghongen/LigandSeek/ligand_finding_v1/inputs/7x7y/experiment.map.gz`，SHA-256 `aa295a612eadcc956facd5d5286b8fd4fd0dcebfc475198f021ae79ddc4f8e44`。
- `/storage/penghongen/LigandSeek/ligand_finding_v1/experiments/7x7y/strict/gt/attempts/489825-hFUfa6xL/prepared/receptor.cif`，SHA-256 `08c1af4662b32389b5d6f588f41088a6faae4e5dcda102b2626f0ba640f96b81`。
- `/storage/penghongen/LigandSeek/ligand_finding_v1/experiments/7x7y/strict/gt/attempts/489825-hFUfa6xL/predictions/find/blobs/F2_blobs.npz`，SHA-256 `3996498aace9896e3064f39908202001a19b8d52582e999d861cacee918be5f5`。
- `/storage/penghongen/LigandSeek/ligand_finding_v1/experiments/7x7y/strict/gt/attempts/489825-hFUfa6xL/predictions/find/inputs/density/7x7y/exp.npz`，SHA-256 `31e149054baf50b675f763c48ca1517c641f5c2d84b8f8344e5db2b9aba58a57`。
- `/storage/penghongen/LigandSeek/ligand_finding_v1/experiments/7x7y/strict/gt/attempts/489825-hFUfa6xL/predictions/match.json`，SHA-256 `e99193eb613617002e5490034561a3d8a363402dcc23f3b056bacc37a0767356`。
- `/storage/penghongen/LigandSeek/ligand_finding_v1/experiments/7x7y/strict/gt/attempts/489825-hFUfa6xL/predictions/build/15/poses.sdf`，SHA-256 `c8ac18d45ef7a9510696795c79e7abd680e6ed2786fd959fc3228a7ab71053d2`。
- `/storage/penghongen/LigandSeek/ligand_finding_v1/experiments/7x7y/strict/gt/attempts/489825-hFUfa6xL/predictions/build/15/ranking.json`，SHA-256 `226902d67881943d4b542f44b683742b5ca791a51f41521e9b486a6a24f77ec6`。

## 本地冻结记录与生产入口

- [gt_spatial_verification.json](<../findings-x-7x7y-author-gtp-p1-strict-ca2/frozen_records/gt_spatial_verification.json>)，SHA-256 `a6591f6d248cc9bfc4e34236fbc109c0ff4c60a2f23acb80df271af068c843a0`。
- [published_alternatives.json](<../findings-x-7x7y-author-gtp-p1-strict-ca2/frozen_records/published_alternatives.json>)，SHA-256 `83c5b575edf6cf1807caa2fd4882188ba16b35ce7b6ee9f27b35b389d6991c43`。

[单页科学声明](<scene.json>)保存本页显示的原件位置、对象与取景。[重建程序](<../findings-x-5wj9-a179-strict-ca2/native_tools/rebuild.py>)读取此声明并调用论文仓库的 ChimeraX 启动器。服务器原件按 `D:/AdaLigand_LigandFinding/server` 镜像，可用 `LIGANDSEEK_SOURCE_MIRROR` 指定另一份镜像。

## 出版产物及重开检查

- [view.cxs](<../../../../Chimera/BACKUP/X/7X7Y/findings-x-7x7y-author-gtp-p1-strict-gt/view.cxs>)，SHA-256 `a6aa561998f9388e1773cb55e753dccee2616872629e1a2414c9959ab00e7927`。
- [view.png](<../../../../Chimera/BACKUP/X/7X7Y/findings-x-7x7y-author-gtp-p1-strict-gt/view.png>)，SHA-256 `7b758b46eca57d58fd68edbf32b0444ceb60a401d19f67def658b2577186cae5`。

[独立进程重开凭据](<reopen.json>)记录图像尺寸、会话对象数，以及原图和重开图缩至 128 × 96 后的通道平均绝对差（0–255）。

## 核糖构型的坐标复核

从本次 GT 严格任务区域 15 的原始 poses.sdf 读取首选记录 24 和第 2 名记录 35（SDF 从零编号）。按 O4′、C1′、C2′、C3′、C4′ 沿糖环依次行进。对四个碳分别从该碳指向前一环邻居、后一环邻居及唯一环外重原子，按此顺序求三个向量的行列式。首选的四个值依次为 −2.45、+2.51、+2.17、+2.55 Å³。第 2 名为 +2.20、−2.47、−2.38、+2.57 Å³。6NPL 和 7BXU 中已按化学组分字典核对的糖环提供同一原子命名下的符号对照。首选的前三个中心反转，C4′ 一致。

## 本地同文的实验说明

服务器上的原始说明在本地逐字节保存。[7X7Y-两个核苷酸口袋](<../../../../../追溯文档/source/Findings/7X7Y/7X7Y-两个核苷酸口袋.md>)。
