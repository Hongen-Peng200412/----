# 8WJX 的 ADP 二磷酸端修订

在人源 P2Y1 受体复合物的同一张冷冻电镜图 EMD-37591 中，8WJX v1.1 和 v2.0 都在作者链 R 的 601 位建入 ADP。两版有相同的 27 个已建重原子，配体的 label asym ID 均为 F。修订主要改变核糖与两个磷酸基团的连接方向。使用早版去配体受体（GT）或 CryoAtom2 建模受体（CA2）时，LigandSeek 都从全图第一个考察区域选出 ADP，首选姿态的二磷酸端均更接近修订坐标。[8WJX 的公开修订记录](https://www.rcsb.org/structure/8WJX) · [EMD-37591 的原始地图与等值面](https://www.ebi.ac.uk/emdb/EMD-37591)

## 原始输入及正式运行

服务器实验根为 `/storage/penghongen/LigandSeek/ligand_finding_v1`。其下 `inputs/8wjx/` 的 `old.cif`、`reference.cif`、`experiment.map.gz`、`sites.json` 和 `provenance.json` 分别保存两版坐标、实验图、受检查的位点以及来源。2025-01-01 的 EMDB 快照、当前主图和实验实际输入解压后有相同的 SHA-256，均为 `d1f15ae6ece51631a6dfd469f0e11143371b5d1f8264c4c391b51dafd2ab6436`。原图分辨率 3.2 Å，网格 256 × 256 × 256，间距 1 Å。[EMDB 历史快照](https://ftp.ebi.ac.uk/pub/databases/emdb_vault/20250101/structures/EMD-37591/map/emd_37591.map.gz)

在服务器冻结的 LigandSeek release 根执行正式命令。

```bash
bash Findings/cases/8wjx/strict.sh
```

初次提交 `0c0c24de9a6cb884d554878c6e22b416b0cda4a6` 的收据为实验根下 `submitted-487455-zJa9FE6x/formal-commands.sh`。后续完成的提交为 `7ec10856`，正式收据为 `submitted-487455-bTaB2w4r/formal-commands.sh`。早期 Prepare 结果被保留并复用。以下为相对实验根的实际输入及结果。

| 条件 | 实际受体文件 | 本次预测、评价与具名位点结果 |
| --- | --- | --- |
| GT | `experiments/8wjx/strict/gt/attempts/487455-CNy8vUpg/prepared/receptor.cif` | `experiments/8wjx/strict/gt/attempts/487455-HfnHrAQZ/` |
| CA2 | `experiments/8wjx/strict/ca2/attempts/487455-VALbjeHf/prepared/receptor.cif` | `experiments/8wjx/strict/ca2/attempts/487455-diD5ufnF/` |

各结果目录的 `predictions/run.json` 指定实际受体、输入、权重及运行参数。`sites.json` 将具名实例和区域对应到 `predictions/find/blobs/F2_blobs.npz` 与 `evaluation/reference_geometry.npz`。两个条件的第一个区域都是 `blob_id=0`，对应新版 `occurrence_id=0`，也均通过最终前景选择。对 GT，候选区域覆盖／实例覆盖为 69.45%／90.94%，对 CA2 为 70.06%／88.30%。两者都在 100% 预算内。候选为两版共同涉及的有机组分 ADP 和胆固醇（CLR）。两者的 Match 原始得分按 ADP、CLR 排列，GT 为 2.56250、−2.59375，CA2 为 2.78125、−4.00000。

## 从实际采样到坐标比较

在各结果目录，从 `predictions/build/0/ranking.json` 的 `self_ranking` 取模型名次，用 `candidates.json` 将采样号连到 `poses.sdf` 内从零起算的记录号，按文件记录原字节提取。用 `evaluation/build.json` 和 `sites.json` 对齐名次与覆盖原子数。四份选中姿态均包含 27 个可见重原子，身份匹配未使用回退。RMSD 在地图世界坐标系中计算，无刚体拟合。允许两个 α 非桥氧以及三个 β 非桥氧各自置换。各分组沿用全配体 RMSD 最小的那一种对应。二磷酸组含 2 个磷及 6 个氧，核糖组含 O5′ 等 9 个重原子，腺嘌呤组含其余 10 个重原子。

| 姿态 | 模型名次 | 采样号／SDF 记录号 | 全配体 RMSD（Å） | 二磷酸组 | 核糖组 | 腺嘌呤组 |
| --- | ---: | --- | ---: | ---: | ---: | ---: |
| 早版 v1.1 | — | — | 2.032 | 3.513 | 1.090 | 0.455 |
| GT 首选 | 1 | 2／2 | 0.983 | 1.303 | 0.880 | 0.744 |
| CA2 首选 | 1 | 2／2 | 1.011 | 1.324 | 0.762 | 0.913 |
| GT 前五中距参考最近 | 2 | 47／47 | 0.707 | 0.962 | 0.712 | 0.393 |
| CA2 前五中距参考最近 | 5 | 11／11 | 0.631 | 0.796 | 0.647 | 0.438 |

两种受体的首选都在二磷酸端改善最多。腺嘌呤端以旧坐标更接近修订参考。前五中最佳的两份姿态需利用修订坐标才能选出，在会话中另行保留。

## 两个磷中心、密度与手性

PA 指由核糖 O5′ 直接连接的磷，PB 为末端磷。旧版 PA 距新版 PB 为 0.280 Å，旧版 PB 距新版 PA 为 0.301 Å。若按同名磷比较，旧版 PA、PB 距修订坐标分别为 2.694、3.089 Å，GT 首选为 1.043、0.745 Å，CA2 首选为 1.025、0.582 Å。相近的两个磷中心位置可以容纳相反的连接次序。

在原图对各重原子中心作三线性插值，按作者推荐等值 0.238，在二磷酸组上达到该值的原子数为旧版 8/8、新版 8/8、GT 首选 7/8、CA2 首选 7/8。四者二磷酸组的平均原图值依次为 0.861、0.746、0.697、0.694。核糖组为 8/9、9/9、8/9、8/9；腺嘌呤组为 10/10、8/10、8/10、7/10。该采样描述一个等值面下的可见范围。本文比较的性能指标是距修订模型的对称 RMSD；原图的两个磷密度峰单独区分连接次序的能力有限。

按原子图与键级将 SDF 连回 CCD 原子名。在该条件的四份 SDF 中，P1、P2 分别对应 PA、PB。以 CCD 形式键级独立从坐标重建 CIP 标记，旧版、新版及四份预测均与 CCD 的四个核糖碳中心一致，C1′、C2′、C3′、C4′ 分别为 R、R、S、R。对 PA 使用同一份显式 P=O 形式键图，CCD、旧版与两份前五最佳得到 S，修订版与两份模型首选得到 R。这个形式标记依赖非桥氧和键级的表示，而对称 RMSD 允许同一磷上的非桥氧互换。此例对手性的结论限于可判定的四个核糖碳中心。

图集稳定名为 `@@backup-8wjx-adp-pose`。图的科学收据和原件清单位于论文仓库的 `画图/画图代码/BACKUP/8WJX/`，初始与最终 CXS、原生 PNG 及逐图操作位于 `画图/Chimera/BACKUP/8WJX/`。本说明的服务器副本位于 `/storage/penghongen/LigandSeek/ligand_finding_v1/figures/8wjx/trace.md`。
