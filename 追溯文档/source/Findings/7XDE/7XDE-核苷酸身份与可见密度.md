# 7XDE 四聚体界面核苷酸位点的身份比较

人源线粒体苹果酸酶 2 的 7XDE（EMD-33145，2.72 Å）在四个亚基界面的调节口袋各沉积一个 NAD，编号均为 601。EMERALD-ID 在同一张图的 A601 示范了另一种读法，用 AMP 解释清楚可见的腺苷酸端。LigandSeek 在全图中找到四处口袋，在 AMP 和 NAD 同场比较中，两种受体下八次均给 AMP 较高原始分。A601 的主图、两半图和原沉积占有率都支持腺苷酸端的位置。现有证据仍允许有序的腺苷酸端连着柔性的 NAD 尾部。 [沉积论文](https://doi.org/10.1038/s42003-023-04930-y) · [EMERALD-ID](https://doi.org/10.1016/j.str.2025.07.002) · [作者 Figure3/Fig3F.pdb](https://doi.org/10.5281/zenodo.14056520)

## 原始材料与计算关系

- 服务器输入 `/storage/penghongen/LigandSeek/ligand_finding_v1/inputs/7xde/experiment.map.gz` 是实际推理的 EMD-33145 主图。沉积旧模型与常规评价均为 7XDE v1.2。原图读出未经重采样，按 NAD A601 全部原子的包围盒各向加 8 Å 裁切。显示时又固定在整个沉积 NAD 周围 3 Å；所有配体面板沿用这个相同范围，灰网使用 EMDB 的作者推荐等值 1.3。 [冻结输入](C:/Users/15919/Desktop/_codex_worktrees/LigandSeek-ligand-finding/Findings/inputs/7xde/provenance.json) · [发布坐标](https://www.rcsb.org/structure/7XDE)
- 两份严格受体条件分别来自 `/storage/penghongen/LigandSeek/ligand_finding_v1/experiments/7xde/strict/gt/attempts/489825-NRKU71wl` 和 `/storage/penghongen/LigandSeek/ligand_finding_v1/experiments/7xde/strict/ca2/attempts/489825-yacn9SBa`。从每份真实 Find 的 F2_blobs、网格、match.json 与原始评价几何重算体素交集和 AMP 减 NAD 的 logit。Find 的 ZYX 整数体素对应图中 XYZ 中心 `origin + (index + 0.5) × voxel_size`。区域图以每侧 4 体素框保留原网格中心，主图只裁剪不重采样。 [23 份服务器文件的路径、大小和 SHA-256](C:/Users/15919/Desktop/论文草稿/画图/画图代码/BACKUP/7XDE/source_reads.json)
- EMERALD-ID Figure3.zip 内 `Figure3/Fig3F.pdb` 的链 `@` 残基 1 AMP 共 23 个 HETATM 重原子，直接使用作者世界坐标。作者模型与沉积受体共有 2,248 个 Cα，未经叠合的原坐标 RMSD 为 0.009 Å，位点 15 Å 内的 66 个 Cα 为 0.055 Å。画图以 CCD 原子名写出同一组坐标；定量比较考虑全部合法磷酸氧映射。 [坐标与映射](C:/Users/15919/Desktop/论文草稿/画图/画图代码/BACKUP/7XDE/external_reference.json) · [作者数据](https://doi.org/10.5281/zenodo.14056520)
- 两个 EMDB 半图分别采用原图原点、步长、各自完整网格统计量和三线性插值。图中只显示原始主图，表内列出两个半图的独立读值。六份公开材料（原始半图、EMDB 条目、原沉积论文全文 XML、作者 Fig3F.pdb、AMP CCD）存放在服务器 `/storage/penghongen/LigandSeek/ligand_finding_v1/figures/7xde/scientific_analysis/sources/`。D 盘镜像位于 `D:/AdaLigand_LigandFinding/server` 加相同服务器路径。 [来源和哈希](C:/Users/15919/Desktop/论文草稿/画图/画图代码/BACKUP/7XDE/external_sources.json) · [逐原子及逐体素结果](C:/Users/15919/Desktop/论文草稿/画图/画图代码/BACKUP/7XDE/density_and_identity.json)
- 全图严格模型的八个位点都取得匹配分，两种受体的这四个区域均被严格 Build 计划以预算跳过。本图中的 AMP 是 EMERALD-ID 的候选构象。原论文采用 D2 对称的重建；三个对照拷贝仅说明模型在同一图的关联位点给分一致。

- 正式 Stage C 保留全部有坐标的重原子，参考中心及正式 NAD 掩膜均包含上述 17 个零占有率原子。A601 的 44 原子冻结中心为 (112.429, 141.144, 140.756) Å；另外只计算 27 个正占有率原子的中心，得到 (109.701, 142.352, 139.690) Å，两中心相距 3.169 Å。GT 和 CA2 的独立 Find 中心距 44 原子中心为 3.454 和 3.398 Å，距 27 原子中心为 0.444 和 0.333 Å。覆盖率表始终采用 44 原子的正式参考，只取正占有率的中心用于解释二者的偏移。 [逐原子占有率与质心](C:/Users/15919/Desktop/论文草稿/画图/画图代码/BACKUP/7XDE/occupancy_review.json)

## 恢复初始状态和各面板

使用 [初始会话](C:/Users/15919/Desktop/论文草稿/画图/Chimera/BACKUP/7XDE/initial.cxs) 可直接打开全部七个材料。若从原始文件开始，将 [四个局部输入](C:/Users/15919/Desktop/论文草稿/画图/画图代码/BACKUP/7XDE/native_inputs.zip) 解压到 `C:/Users/15919/AppData/Local/Temp/ligandseek-evidence-inputs/match-alternative-7xde`，按 [服务器原件表](C:/Users/15919/Desktop/论文草稿/画图/画图代码/BACKUP/7XDE/source_reads.json) 的绝对 D 盘路径保留沉积坐标和各自实际受体，然后在独立窗口粘贴 [初始命令](C:/Users/15919/Desktop/论文草稿/画图/Chimera/BACKUP/7XDE/initial.md)。每个面板的说明内提供一段可粘贴的原生命令。最后保存时的完整调用保存在 [出图命令](C:/Users/15919/Desktop/论文草稿/画图/画图代码/BACKUP/7XDE/commands.json)，五个会话的地图字节、世界原点和相机记录在 [独立重开收据](C:/Users/15919/Desktop/论文草稿/画图/画图代码/BACKUP/7XDE/reopen.json)。

- [沉积 NAD 与局部密度](C:/Users/15919/Desktop/论文草稿/画图/Chimera/BACKUP/7XDE/nad-primary.md)。蓝色为 NAD 的腺苷酸共有端，橙色为第二磷酸、烟酰胺侧核糖和烟酰胺环。橙色包含占有率为零的沉积原子。灰网为原始 EMD-33145 主图 1.3。范围涵盖整份沉积 NAD 周围 3 Å。
- [作者同图 AMP 与局部密度](C:/Users/15919/Desktop/论文草稿/画图/Chimera/BACKUP/7XDE/amp-primary.md)。蓝色为 EMERALD-ID 在同图给出的 A601 AMP。原始实验密度、显示范围、相机与沉积 NAD 图一致，仍保留较长 NAD 尾端所在区域。
- [去配体沉积受体的独立定位](C:/Users/15919/Desktop/论文草稿/画图/Chimera/BACKUP/7XDE/gt-find.md)。蓝色为作者 AMP，浅绿为 GT 全图区域 3，灰网为 EMD-33145 主图 1.3。区域 3 是第 4 个考察区域，AMP 原始分比 NAD 高 1.31250。
- [CryoAtom2 受体的独立定位](C:/Users/15919/Desktop/论文草稿/画图/Chimera/BACKUP/7XDE/ca2-find.md)。蓝色为作者 AMP，青色为 CA2 全图区域 2，灰网为 EMD-33145 主图 1.3。区域 2 是第 3 个考察区域，AMP 原始分比 NAD 高 1.06250。
