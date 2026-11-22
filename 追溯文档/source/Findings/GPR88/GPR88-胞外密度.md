# GPR88 两份独立样品的胞外未归属密度

无药样品 7WZ4 / EMD-32904（3.0 Å）和加入 2-PCCA 的样品 7EJX / EMD-31164（2.4 Å）分别进行了整图盲推理。每份样品分别使用旧版去配体受体和根据序列、实验图构建的 CryoAtom2 受体。后备图第 6 页的稳定名为 `@@backup-gpr88-extracellular-density`。两份独立重构均在相同胞外口袋反复观察到未归属密度。当前没有该位置的配体身份或原子姿态真值。[原研究](https://pmc.ncbi.nlm.nih.gov/articles/PMC9061749/) · [无药样品](https://www.rcsb.org/structure/7WZ4) · [加药样品](https://www.rcsb.org/structure/7EJX)

## 材料与运行记录

服务器实验根为 `/storage/penghongen/LigandSeek/ligand_finding_v1`。公开主图保存在 `inputs/<pdb>/experiment.map.gz`；`old.cif` 为用于取受体与登记口袋的沉积坐标，7WZ4 为 v1.1，7EJX 为 v1.0。`gt.json`、`ca2.json` 固定输入，`sites.json` 保存作者链 R 的 W84、G117、G121、W322 这四个锚点，严格推理没有读取其参考坐标。每个样品的输入候选为胆固醇（CLR）、2-PCCA（J5F）、油酸（OLA）、棕榈酸（PLM）、胆固醇半琥珀酸酯（Y01）。两份原图在公开条目中的作者等值面分别为 0.14 和 0.10，原研究在两样品中都提到该胞外密度。加药样品另在胞内建入 J5F，三份胆固醇靠近胞内药物。同批纯化均使用含 CHS 的去垢剂。

每个冻结尝试位于 `experiments/<pdb>/strict/<条件>/attempts/<编号>/`，正式入口分别为 `bash Findings/cases/7wz4/strict.sh` 和 `bash Findings/cases/7ejx/strict.sh`。从生成受体的那次尝试读取 `prepared/receptor.cif`，从实际推理的那次尝试读取 `predictions/run.json`、`predictions/find/blobs/F2_blobs.npz`、`predictions/find/inputs/density/<pdb>/exp.npz`、`predictions/plan.json`、`predictions/build.json` 及姿态文件。下列编号为项目内部编号。

|样品|受体输入|Prepare 尝试|推理尝试|原始区域号|完整体素数|Find 最终选择|
|---|---|---|---|---:|---:|---|
|7WZ4|沉积|487455-6n4omrEE|487455-XZBALMs0|0|282|否|
|7WZ4|CryoAtom2|487455-h9b4UPE9|487455-iEeyBfI6|0|360|否|
|7EJX|沉积|487455-F3iRvglP|487455-OnUbiQo4|0|375|是|
|7EJX|CryoAtom2|487455-0VLbkIYP|487455-wiM1OI0G|0|380|是|

`figures/gpr88/pocket_evidence.json` 及 `pocket_evidence_method.txt` 保存完整 CPU 复核与计算命令。采用固定的四 Cα 质心，以 15 Å 内 62 对同名受体 Cα 将 7WZ4 刚体配准到 7EJX，配准 RMSD 为 1.503 Å。对无药样品冻结参照周围 12 Å 内的 1 Å 网格点，用同一变换在加药样品采样。两边都距各自已建蛋白重原子至少 3 Å 的 1,105 个位置中，分别有 141 和 139 个位置达到各自作者等值面，70 个位置共同达到。70 / 70 个共同位置与两张图相应 Find 区域中的任一体素中心距离均 ≤ 1 Å，分别对两种受体条件成立。这描述两次采集的重复定位，不等同于独立半图验证；两个 EMDB 条目的公开文件仅有主图。两张样品图的实际密度形状容许差别。

纸面颜色取自 ChimeraX 1.10.1 原生操作。原图与四个 `F2_blobs.npz` 的每个体素按各自的原点、间距及编号还原。青色体只截取本图原生网格满足固定 12 Å 球与 3 Å 蛋白排除条件的点，保留这些点的原始值。蓝色半透明和紫红网格分别显示沉积受体与 CryoAtom2 受体对应的完整二值区域。金色为四个沉积 Cα。全景中的洋红色和灰紫色分别为已建的胞内药物和胆固醇。首选脂肪酸的模型姿态没有入图，四个 SDF 的 C9=C10 均标为 STEREOANY，其实际烯键二面角为 144.2°、156.4°、177.5°、143.6°。仅据当前图和五种候选的排序不能确定顺式油酸。

逐图代码、各原件绝对路径与校验值位于本地论文仓库 `画图/画图代码/BACKUP/GPR88/`。原样镜像位于 `D:/AdaLigand_LigandFinding/server/`。每份会话按样本分别保存在 `画图/Chimera/BACKUP/GPR88/{7wz4,7ejx}/`。本说明在服务器位于 `/storage/penghongen/LigandSeek/ligand_finding_v1/figures/gpr88/trace.md`，在本地位于 `追溯文档/source/GPR88-胞外密度.md`。
