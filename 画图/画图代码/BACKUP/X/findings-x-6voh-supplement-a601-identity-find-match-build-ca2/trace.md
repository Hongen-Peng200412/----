# findings-x-6voh-supplement-a601-identity-find-match-build-ca2

本页考察 6VOH 的A 链 601 位核苷酸。实验以CryoAtom2 受体（CA2）从整图先找位置，再选身份和建模。完整运行从全图找回该位点并选出与 EMERALD-ID 同图解释一致的身份。首选姿态距作者参照 4.068 Å，原排名前五中最近也为 3.947 Å。空间定位和候选选择可讨论；姿态未达 3 Å 门槛。同批颗粒的聚焦重建 6VOI 沉积 ATP，这个结果允许部分占有和不同磷酸状态。

## 实验和参照

本页使用 6VOH 的 A601 nucleotide，实验条件为 find-match-build-ca2，比较参照为 Same-map author ADP。

## 服务器原始追溯与计算文件

- `/storage/penghongen/LigandSeek/ligand_finding_v1/figures/6voh/scientific_analysis/trace.md`，SHA-256 `f874261e43a3d931be56d2f6a2e204530b3cf4b35b3618355e6eda8fad486648`。
- `/storage/penghongen/LigandSeek/ligand_finding_v1/inputs/6voh/experiment.map.gz`，SHA-256 `6def5ae717898f02d13cefe292dc1a402549dd7989627cad7e29fd1d878f1cbb`。
- `/storage/penghongen/LigandSeek/ligand_finding_v1/experiments/6voh/strict/ca2/attempts/487453-CEmzPw6I/prepared/receptor.cif`，SHA-256 `23bdc4b034a1b2ac58278035eed841a4d0a31488569603d304505ee9723cc0bc`。
- `/storage/penghongen/LigandSeek/ligand_finding_v1/experiments/6voh/strict/ca2/attempts/487453-CEmzPw6I/predictions/find/blobs/F2_blobs.npz`，SHA-256 `df754453e1f4155490eaeef1c498a07b5420f5d7ea9c9294ea0d594e4a671d7f`。
- `/storage/penghongen/LigandSeek/ligand_finding_v1/experiments/6voh/strict/ca2/attempts/487453-CEmzPw6I/predictions/find/inputs/density/6voh/exp.npz`，SHA-256 `be3e850984c23e9bb894abe5f6d3102be72885d2399a1babbf90a7f10d7a428e`。
- `/storage/penghongen/LigandSeek/ligand_finding_v1/experiments/6voh/strict/ca2/attempts/487453-CEmzPw6I/predictions/match.json`，SHA-256 `9d3823573efa08f0a0da550307b112bc19e30cd5451c3ebdfce997c28722d7c0`。
- `/storage/penghongen/LigandSeek/ligand_finding_v1/supplement_20261122/match/experiments/6voh/find-match-build/ca2/attempts/489825-01/predictions/build/4/scientific_input.json`，SHA-256 `11a252c7d185afc6b216e2f17ce2fe55fd40fdee4297ad5058b643ca41052590`。
- `/storage/penghongen/LigandSeek/ligand_finding_v1/supplement_20261122/match/experiments/6voh/find-match-build/ca2/attempts/489825-01/predictions/build/4/ranking.json`，SHA-256 `4f8fd91911277d982026639eb5e1b9bd815d7a6596e9c160ff964076f796f195`。
- `/storage/penghongen/LigandSeek/ligand_finding_v1/supplement_20261122/match/experiments/6voh/find-match-build/ca2/attempts/489825-01/predictions/build/4/poses.sdf`，SHA-256 `d1c4dd797c2afbbdc9048fa0d2d49a30d9d3b4acfc84db8df83ca73e59819fb6`。

## 本地冻结记录与生产入口

- [位点与姿态.json](<../findings-x-6voh-a601-identity-match-only-gt/frozen_records/补充实验/原件/find-match-build-ca2/位点与姿态.json>)，SHA-256 `db0c7d3fdcc4d4e77c11b1f7e2e4ef3ecc33b16738a0f762e1b027156a6f3748`。

[单页科学声明](<scene.json>)保存本页显示的原件位置、对象与取景。[重建程序](<../findings-x-5wj9-a179-strict-ca2/native_tools/rebuild.py>)读取此声明并调用论文仓库的 ChimeraX 启动器。服务器原件按 `D:/AdaLigand_LigandFinding/server` 镜像，可用 `LIGANDSEEK_SOURCE_MIRROR` 指定另一份镜像。

## 出版产物及重开检查

- [view.cxs](<../../../../Chimera/BACKUP/X/6VOH/findings-x-6voh-supplement-a601-identity-find-match-build-ca2/view.cxs>)，SHA-256 `9938e789c797b84373a58bcf609bed209fe6c6f2ff8b4ce3d42fe04d402ffe96`。
- [view.png](<../../../../Chimera/BACKUP/X/6VOH/findings-x-6voh-supplement-a601-identity-find-match-build-ca2/view.png>)，SHA-256 `b338b9c24c16ac8ef1c77402d53dc1c20d979a54ba5be827ea83c5e4b73a76af`。

[独立进程重开凭据](<reopen.json>)记录图像尺寸、会话对象数，以及原图和重开图缩至 128 × 96 后的通道平均绝对差（0–255）。

## 本地同文的实验说明

服务器上的原始说明在本地逐字节保存。[6VOH-旧中心匹配与磷酸端](<../../../../../追溯文档/source/Findings/6VOH/6VOH-旧中心匹配与磷酸端.md>)。
