# 从 7BSP 原始运行到末端磷酸的密度图

图中讨论人 ATP11C–CDC50A 的 ACP A1101。EMERALD Fig. 4f 使用同一张 EMD-30163 重对接，公开的 X1 ACP、赖氨酸和周围受体与沉积世界坐标相容。文献坐标来自其补充数据文件中的 `muenks_etal_figure_structures/4F_7bsp_ACP_dock.pdb`，整件 SHA-256 为 `f80d4a97076a1ea551d3bae573c307f7844d5e75f9be04e7a67c82722e816a35`。本图使用服务器已归档的原件，核对全部 31 个作者重原子及其名称。其氧命名依据 CONECT 连接图与 CCD 的 24 组可能对应处理。[结构原始研究](https://doi.org/10.1016/j.celrep.2020.108208) · [文献计算替代构象](https://doi.org/10.1038/s41467-023-36732-5) · [服务器来源和摘要](source_reads.json)

旧中心均为 (95.508, 116.001, 149.657) Å，与输入的 A1101 可见重原子质心一致。GT、CA2 各有 50 个 SDF，按实际 self_ranking 递减、相同分数按采样编号递增；原始样本、SDF、评分与正式 poses.json 逐项关联。选取完整 31 原子误差最小的等价对应，沿用到 PG 加三个非桥氧组成的 γ 端，以及其余 27 个重原子。四个核糖手性碳按实际 3D 坐标确定。对外部坐标核查的模型分子全部保持原始世界坐标，外部输入文件逐字节冻结。常规 Evaluate 的沉积参照和外部 EMERALD 参照在收据中有独立字段。[逐构象、逐原子和局部接触](scientific_receipt.json)

GT 首选样本 47 的全体、γ 端、其余 27 原子距 EMERALD 分别为 1.283、1.852、1.176 Å。原沉积对应 1.915、3.642、1.499 Å。γ 的 4 个原子贡献整体平方距离下降的 62.8%，PG 单原子也由 3.024 移至 1.877 Å。GT 首选的三个 γ 氧到沉积受体 Lys795 NZ 的最近距离为 3.16 Å，沉积为 4.37 Å。4.0 Å 主图上，按作者推荐等值 0.0158，GT 首选 γ 有 3/4 个原子过等值，其余 20/27；沉积是 2/4、22/27。糖环四个碳在 GT、CA2 的前五实际构象中均与沉积及作者坐标一致。磷酸中心对等价氧和形式键级敏感。CA2 第 5 名样本 0 的全体为 1.872 Å，但 γ 为 4.307 Å、0/4 过等值。使用 CA2 自身相应的 Lys788 NZ 而非将 GT 结构移到 CA2 条件中。[EMDB 条目](https://www.ebi.ac.uk/emdb/EMD-30163) · [ACP 化学组分](https://www.rcsb.org/ligand/ACP)

科研原件位于服务器根 `/storage/penghongen/LigandSeek/ligand_finding_v1/`。两种受体的成功尝试分别为 `experiments/7bsp/build-only/gt/attempts/487453-CMvlj73u` 与 `experiments/7bsp/build-only/ca2/attempts/487453-TfDngkVn`；实际使用的受体位于 `inputs/7bsp/prepared/{gt,ca2}/receptor.cif`。作者 PDB 原件在 `figures/7bsp/scientific_analysis/raw_evidence/4F_7bsp_ACP_dock.pdb`。原样镜像为 `D:/AdaLigand_LigandFinding/server/` 后接服务器路径。每幅视图从相同初始会话执行其对应的一组原生指令。重开时先移开四份单条 SDF 和解压的主图，核实会话中的完整密度和重原子与原坐标一致。[视角与重建](README.md) · [独立重开验证](reopening.json)

本页的原生会话和教程归入论文仓库 `画图/Chimera/BACKUP/7BSP-oldcenter/`，页面定义、数据收据及来源归入 `画图/画图代码/BACKUP/7BSP-oldcenter/`。服务器本页专目录为 `/storage/penghongen/LigandSeek/ligand_finding_v1/figures/7bsp-oldcenter/`，其中 `native/` 保存 4 份 CXS、3 张 PNG 和 3 篇教程。[服务器归档核验](server_trace_receipt.json) · [页面定义](page_layout.json)
