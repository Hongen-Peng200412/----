# findings-x-6voh-supplement-a601-pose3-match-build-union-gt

本页考察 6VOH 的A 链 601 位 ADP。实验在早版配体中心以早版去配体受体（GT）从候选中选身份，并以实际所选身份建模。沉积模型与 EMERALD-ID 针对同图的解释在配体身份上有分歧。Match 实际选中的分子交给 Build。图中橙色为 原排名第 3，为原排名前五中最近的一份的实际姿态（样本 28），蓝色为作者替代坐标。全部重原子按对称等价关系在本图固定坐标系比较，RMSD 为 2.177 Å，介于 2 和 3 Å。原排名前五的评价使用了参照坐标。同批颗粒的聚焦重建 6VOI 沉积 ATP，这个结果允许部分占有和不同磷酸状态。

## 实验和参照

本页使用 6VOH 的 A601 ADP，实验条件为 match-build-union-gt，比较参照为 EMERALD-ID author same-map alternative; Figure3/Fig3B.pdb。

## 服务器原始追溯与计算文件

- `/storage/penghongen/LigandSeek/ligand_finding_v1/figures/6voh/scientific_analysis/trace.md`，SHA-256 `f874261e43a3d931be56d2f6a2e204530b3cf4b35b3618355e6eda8fad486648`。
- `/storage/penghongen/LigandSeek/ligand_finding_v1/inputs/6voh/experiment.map.gz`，SHA-256 `6def5ae717898f02d13cefe292dc1a402549dd7989627cad7e29fd1d878f1cbb`。
- `/storage/penghongen/LigandSeek/ligand_finding_v1/experiments/6voh/strict/gt/attempts/487453-eludUGXt/prepared/receptor.cif`，SHA-256 `563cb23c62ceecdabc37bf5ae3d8319769614c0f74c6c548a0f98ce1ef4fd585`。
- `/storage/penghongen/LigandSeek/ligand_finding_v1/supplement_20261122/match/experiments/6voh/match-build-union/gt/attempts/489825-01/predictions/build/0/scientific_input.json`，SHA-256 `722690943744f2c7992bcf6c028c46c696dddf9400e75ce131a7f5e7cf7304e7`。
- `/storage/penghongen/LigandSeek/ligand_finding_v1/supplement_20261122/match/experiments/6voh/match-build-union/gt/attempts/489825-01/predictions/build/0/ranking.json`，SHA-256 `67abde042eae9393ffd7d0e6d28ee145562c46dbb2b3f6354f86699385e9d38e`。
- `/storage/penghongen/LigandSeek/ligand_finding_v1/supplement_20261122/match/experiments/6voh/match-build-union/gt/attempts/489825-01/predictions/build/0/poses.sdf`，SHA-256 `ec0576fd1e328b453f0b2b57d2ce9268be8c7a57c5d1f521218a2572a0f4065d`。
- `/storage/penghongen/LigandSeek/ligand_finding_v1/inputs/6voh/external_reference.json`，SHA-256 `4db5d8c5e6519682e6d573320e82a2f0dbadb8628c6796632cbc453af550e1e4`。

## 本地冻结记录与生产入口

- [位点与姿态.json](<../findings-x-6voh-a601-identity-match-only-gt/frozen_records/补充实验/原件/match-build-union-gt/位点与姿态.json>)，SHA-256 `e390b270dd0b805ba019d6714e5277b7c9a1dff2a3a1292b7bb9c5c6e2576c7d`。

[单页科学声明](<scene.json>)保存本页显示的原件位置、对象与取景。[重建程序](<../findings-x-5wj9-a179-strict-ca2/native_tools/rebuild.py>)读取此声明并调用论文仓库的 ChimeraX 启动器。服务器原件按 `D:/AdaLigand_LigandFinding/server` 镜像，可用 `LIGANDSEEK_SOURCE_MIRROR` 指定另一份镜像。

## 出版产物及重开检查

- [view.cxs](<../../../../Chimera/BACKUP/X/6VOH/findings-x-6voh-supplement-a601-pose3-match-build-union-gt/view.cxs>)，SHA-256 `b717b23939418bee4a8c7c19b094960de4b4d743afb0ca9e394de3a3051ea23d`。
- [view.png](<../../../../Chimera/BACKUP/X/6VOH/findings-x-6voh-supplement-a601-pose3-match-build-union-gt/view.png>)，SHA-256 `84a49806fdc09cd1c262a16fbc1ed364a066ab703e4b3b792c61f77aa06dbadc`。

[独立进程重开凭据](<reopen.json>)记录图像尺寸、会话对象数，以及原图和重开图缩至 128 × 96 后的通道平均绝对差（0–255）。

## 本地同文的实验说明

服务器上的原始说明在本地逐字节保存。[6VOH-旧中心匹配与磷酸端](<../../../../../追溯文档/source/Findings/6VOH/6VOH-旧中心匹配与磷酸端.md>)。
