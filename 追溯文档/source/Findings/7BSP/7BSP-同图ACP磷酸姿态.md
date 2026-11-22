# 7BSP A1101 ACP 的原件与图件

本图对应同一张图上已发表的两个 ACP 模型。沉积来自人源 ATP11C–CDC50A 结构 7BSP v1.2。EMERALD 作者对 EMD-30163 做同图重拟合，Fig. 4e、f 展示此例。原 ZIP 是论文 Supplementary Data 1，内部文件名为 `muenks_etal_figure_structures/4F_7bsp_ACP_dock.pdb`，压缩包 SHA-256 为 `0bd91782f64451222eff207741118c8b43cd1d213a5fc68878db58fc704274eb`，原样 PDB 成员 SHA-256 为 `f80d4a97076a1ea551d3bae573c307f7844d5e75f9be04e7a67c82722e816a35`。[结构条目](https://www.rcsb.org/structure/7BSP) · [论文及作者数据](https://pmc.ncbi.nlm.nih.gov/articles/PMC9976687/#data-availability) · [EMD-30163](https://www.ebi.ac.uk/emdb/EMD-30163)

## 科学原件

服务器实验根为 `/storage/penghongen/LigandSeek/ligand_finding_v1`，D 盘按服务器绝对路径层级原样镜像。EMERALD 作者 PDB 从 ZIP 按成员摘要提取，归档到病例的 `figures/7bsp/scientific_analysis/raw_evidence/4F_7bsp_ACP_dock.pdb`。图和收据在 D 盘镜像之外生成。

| 条件 | 来源 |
|---|---|
| 提交坐标与密度 | `inputs/7bsp/old.cif`、`inputs/7bsp/experiment.map.gz`，编号 A1101，label D，31 个建模重原子。 |
| GT | `/storage/penghongen/LigandSeek/ligand_finding_v1/experiments/7bsp/strict/gt/attempts/489825-Js4RVCrv` 下的排名、SDF、参考坐标、受体和结果。 |
| CA2 | `/storage/penghongen/LigandSeek/ligand_finding_v1/experiments/7bsp/strict/ca2/attempts/489825-7S3be7Iq` 下的排名、SDF、参考坐标、受体和结果。 |

两份原始 SDF 每份含 50 个构象。排名来自各自的 `predictions/build/0/ranking.json`，原子坐标来自同一冻结运行的 `poses.sdf`。把参考几何的 CCD 形式键级、作者 PDB 的 CONECT 重原子图分别建图并按元素求同构，得到与预登记清单一致的全部 24 种映射。固定世界坐标 RMSD 不进行配体内部重合。每份前五姿态到沉积的距离同时用 RDKit CalcRMS 计算，并与原始 Evaluate 数值核对。图中全图为原始实验密度，等值 0.0158 为作者推荐值。[来源文件和摘要](C:/Users/15919/Desktop/论文草稿/画图/画图代码/BACKUP/7BSP/source_reads.json) · [完整科学收据](C:/Users/15919/Desktop/_codex_worktrees/LigandSeek-ligand-finding/Findings/cases/7bsp/strict_pose_density.json) · [原图元数据](https://pdbj.org/emnavi/quick.php?id=EMD-30163)

## 终态图件

每个图以同一初态、取景矩阵、尺度和地图窗口开始。明细给出整个文件的 SHA-256。图像恢复使用每个视角的原生单行命令。独立重开时暂时移开作者文件、4 份单构象 SDF 和解压后的原图，仍能读取三维全图的全部体素，四幅输出与独立渲染及从初态原生命令复制的图像均逐像素一致。[重开收据](C:/Users/15919/Desktop/论文草稿/画图/画图代码/BACKUP/7BSP/reopen.json)

| 文件 | 字节 | SHA-256 |
|---|---:|---|
| [strict_pose_density.json](C:/Users/15919/Desktop/_codex_worktrees/LigandSeek-ligand-finding/Findings/cases/7bsp/strict_pose_density.json) | 78708 | `d2f2b2f44eb24fa225e69030140bebd1eb98b60b4bdfae935c61684c7b125b28` |
| [ca2-1.cxs](C:/Users/15919/Desktop/论文草稿/画图/Chimera/BACKUP/7BSP/ca2-1.cxs) | 20089010 | `aad7f5f1740503edcb86c254cc620e7dd8b37f60c62a51e8cbcf756c545eedc1` |
| [ca2-1.png](C:/Users/15919/Desktop/论文草稿/画图/Chimera/BACKUP/7BSP/ca2-1.png) | 152453 | `8a704a517edda4560c96df5f51dbf01ce05719ac3ee9fab952fd113c867a9138` |
| [deposited.cxs](C:/Users/15919/Desktop/论文草稿/画图/Chimera/BACKUP/7BSP/deposited.cxs) | 20087588 | `5dc59e559340088ddcec75d8f19cbce529e093ea35986aff00ad7bc0eeec9cc3` |
| [deposited.png](C:/Users/15919/Desktop/论文草稿/画图/Chimera/BACKUP/7BSP/deposited.png) | 158636 | `c3804a4fcaed67a98860d4ec58b2fa7d1b7d4dd6aa731eb67131b2a8fc5ea334` |
| [gt-1.cxs](C:/Users/15919/Desktop/论文草稿/画图/Chimera/BACKUP/7BSP/gt-1.cxs) | 20088561 | `02e43e6dbd9e0ffe64dcb15c6eccd4719e258877676e49ace76c93837f2097ab` |
| [gt-1.png](C:/Users/15919/Desktop/论文草稿/画图/Chimera/BACKUP/7BSP/gt-1.png) | 144476 | `303a54217315992a867e51cf47f8989b52569b26fb8ba7ad03efe16117aa9410` |
| [gt-4.cxs](C:/Users/15919/Desktop/论文草稿/画图/Chimera/BACKUP/7BSP/gt-4.cxs) | 20088900 | `eb22925481cbb6a7f6d3c3246becf81c499694aad3389bb1a2528c0c4c6e6826` |
| [gt-4.png](C:/Users/15919/Desktop/论文草稿/画图/Chimera/BACKUP/7BSP/gt-4.png) | 139396 | `f3e1ee6b3e01f9dbfa8d0e19094aa49131ca9dea106a4f6dfc57ac782bbf716b` |
| [initial.cxs](C:/Users/15919/Desktop/论文草稿/画图/Chimera/BACKUP/7BSP/initial.cxs) | 20151322 | `ca2518e6d43e51021682cf86d886c14b5ee72635ccd591960a3ea306b6cf2e1c` |


## 从原件恢复和复核

[初态的原生单行命令](C:/Users/15919/Desktop/论文草稿/画图/Chimera/BACKUP/7BSP/initial.md) 读取 [保真材料包](C:/Users/15919/Desktop/论文草稿/画图/画图代码/BACKUP/7BSP/native_inputs.zip) 和已归档的原始提交坐标、两套正式受体及实验图。保真包的四份 SDF 与其 `poses.sdf` 中含原始行末符的记录逐字节相同。[索引、摘要和历史脚本原址](C:/Users/15919/Desktop/论文草稿/画图/画图代码/BACKUP/7BSP/native_inputs.json) · [端基误差和接触复算方法](C:/Users/15919/Desktop/论文草稿/画图/画图代码/BACKUP/7BSP/README.md) · [实际复算](C:/Users/15919/Desktop/论文草稿/画图/画图代码/BACKUP/7BSP/science_recheck.json) · [独立目录重建](C:/Users/15919/Desktop/论文草稿/画图/画图代码/BACKUP/7BSP/self_contained_replay.json)。


复现时使用同一批科研原件，另择空目录恢复初态，生成终态后移开该目录的输入再从 CXS 打开。7BSP 四幅终态均为 0 差异像素，六份配体各 31 个重原子在原会话与重建会话之间逐原子坐标相同。 初态、终态的相机和内嵌地图均已检查。[独立重建、重放和重开收据](C:/Users/15919/Desktop/论文草稿/画图/画图代码/BACKUP/7BSP/self_contained_replay.json)。
