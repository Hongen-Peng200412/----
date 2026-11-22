# 9OTY v3.0 的事后比对来源

登记第 25 项的模型输入为 EMD-70862、早版去配体受体或 CryoAtom2 受体，以及非立体化学候选骨架。新增加的 v3.0 坐标只用于事后计分。登记第 26 项指出早中期 R 型和 v3.0 的 S 型无法由 Match 区分。从正式运行中读回的 200 份 SDF 记录来自四个有建模输出的条件，另两个条件因 Find 未命中而没有姿态。严格 GT 与 Find+Build GT 共用位置且首选相同，不构成两份独立结构证据。v3.0 于 2026-11-18 发布，早于本次模型实验。[9OTY 修订历史](https://www.rcsb.org/versions/9OTY)

## 坐标和图的身份

v1.1 与 v2.2 均为作者链 B 的 A1CEH 502，v3.0 为作者链 D 的 A1CEK 1；三版均将 EMD-70862 列为对应实验图。v1.1、v2.2 的 wwPDB 存档解压字节 SHA-256 与严格实验服务器的 `inputs/9oty/old.cif` 和 `reference.cif` 对应相同。v3.0 官方压缩原件 SHA-256 为 `eccfa99ee4bf4625b42185eb7fb50a8c25b593a6ae348cae2ff1043d93347284`，解压后为 `be5acdad6e49167c14050fe8b0dec310398f07dc6263b8e05915f92ca9672b95`。[官方历史坐标](https://files-versioned.wwpdb.org/pdb_versioned/data/entries/ot/pdb_00009oty/pdb_00009oty_xyz_v3-0.cif.gz)

三版在同一世界坐标系比较，不做刚体叠合。按作者链、编号、插入码、残基名称匹配 Cα；v1.1、v2.2 各有 1,438 个 Cα 能和 v3.0 对应，v3.0 配体周围 12 Å 内各有 68 个。后者与 v3.0 的未拟合 RMSD 分别为 0.192 和 0.190 Å。v3.0 配体质心与两份较早配体相距 0.119 和 0.889 Å。当前主图与 2026-01-01 档案解压后的完整 MRC 相同。使用主图作者等密度 0.0346，所有面板共用同一观察方向及密度范围。[原图条目](https://www.ebi.ac.uk/emdb/EMD-70862) · [作者等密度](https://pdbj.org/emnavi/quick.php?id=emdb-70862)

## 首选如何取得，原子如何比较

严格 GT 只在全图第 2 个区域与该实例达标配对，双向覆盖为 59.4%／67.4%，位于三份参考实例的 100% 预算内。模型选中与 A1CEH 相同的非立体骨架。建模自评分先选出样本 3（SDF 下标 3），此即模型原首选。图中两份历史坐标和实际 SDF 均未参与任何额外重拟合。原候选列表与原排名在不同评估参考下保持一致。CA2 从全图自行定位时未命中。

比较使用 27 个可见重原子，通过 v3.0 自带 CCD 化学键表与 Evaluate 的 A1CEH 重原子模板建立非手性同构。该图有两种对称映射，交换单取代苯环的邻位与间位。对各构象选使全分子固定图坐标 RMSD 最小的映射，沿同一映射计算三个互不重叠基团的 RMSD。C17 的 R/S 通过 CCD 带键级模板和实际坐标赋值。原子名对应、两种排列、所有名次的 SDF 下标及 SHA、全分子与基团误差均记录在[科学收据](scientific_receipt.json)。独立 RDKit `CalcRMS` 对 202 次比较的最大绝对差小于 4 × 10⁻¹⁵ Å。

## 服务器和本地副本

服务器根为 `/storage/penghongen/LigandSeek/ligand_finding_v1`。固定坐标、主图和原结果来自 `inputs/9oty/` 及 `experiments/9oty/{strict,find-build,build-only}/` 下指定尝试。v3.0 官方归档原件另存于 `figures/9oty-v3/pdb_00009oty_xyz_v3-0.cif.gz`，未修改任何原推理输入。52 件原件的服务器绝对路径、精确字节数、SHA-256 以及 D 盘镜像全列于[原件清单](source_reads.json)。D 盘根为 `D:/AdaLigand_LigandFinding/server/`，后接同一服务器绝对路径。仅原样文件进入镜像。

图的显示链为[页面说明](page_layout.json)、[三幅 ChimeraX 原生图及会话](README.md)、[原生命令](commands.json)、[源原件](source_reads.json)。图中未展示按 v3.0 最小距离挑出的其他模型名次。[重开收据](reopening.json)

