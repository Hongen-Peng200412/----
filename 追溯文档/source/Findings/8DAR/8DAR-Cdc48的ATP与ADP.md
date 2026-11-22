# 8DAR A901 的整图匹配与第三个磷酸

A901 两次全图选择 ADP，与 EMERALD-ID 的同图重拟合一致。主图上沉积 γ-P 和三个末端氧均超过推荐等值，两个半图都在 γ-P 处有信号，但末端氧更弱。这一例支持定位与候选偏好，样品中 ATP/ADP 的占有率仍未确定。 [运行前登记的六个 901 位点](C:/Users/15919/Desktop/_codex_worktrees/LigandSeek-ligand-finding/Findings/cases/8dar/ATP和ADP的逐位点对照.md) · [六个 902 的事后对照](C:/Users/15919/Desktop/_codex_worktrees/LigandSeek-ligand-finding/Findings/cases/8dar/902口袋事后对照.md) · [主图与半图全部原子密度](C:/Users/15919/Desktop/_codex_worktrees/LigandSeek-ligand-finding/Findings/cases/8dar/A901主图半图与替代结构.json) · [两种真实 Find 区域和直接复算](C:/Users/15919/Desktop/_codex_worktrees/LigandSeek-ligand-finding/Findings/cases/8dar/原生图采样与902对照.json)

|原生面板|CXS|PNG|原生命令与逐步说明|
|---|---|---|---|
|六聚体的 901 ATP 与 902 ADP|[会话](C:/Users/15919/Desktop/论文草稿/画图/Chimera/BACKUP/8DAR/initial.cxs)|[图片](C:/Users/15919/Desktop/论文草稿/画图/Chimera/BACKUP/8DAR/initial.png)|[教程](C:/Users/15919/Desktop/论文草稿/画图/Chimera/BACKUP/8DAR/initial.md)|
|A901 的两份严格 Find 原始区域|[会话](C:/Users/15919/Desktop/论文草稿/画图/Chimera/BACKUP/8DAR/strict.cxs)|[图片](C:/Users/15919/Desktop/论文草稿/画图/Chimera/BACKUP/8DAR/strict.png)|[教程](C:/Users/15919/Desktop/论文草稿/画图/Chimera/BACKUP/8DAR/strict.md)|
|A901 沉积 γ 磷酸的实验主图|[会话](C:/Users/15919/Desktop/论文草稿/画图/Chimera/BACKUP/8DAR/primary.cxs)|[图片](C:/Users/15919/Desktop/论文草稿/画图/Chimera/BACKUP/8DAR/primary.png)|[教程](C:/Users/15919/Desktop/论文草稿/画图/Chimera/BACKUP/8DAR/primary.md)|
|A901 的第一份原始半图|[会话](C:/Users/15919/Desktop/论文草稿/画图/Chimera/BACKUP/8DAR/half1.cxs)|[图片](C:/Users/15919/Desktop/论文草稿/画图/Chimera/BACKUP/8DAR/half1.png)|[教程](C:/Users/15919/Desktop/论文草稿/画图/Chimera/BACKUP/8DAR/half1.md)|
|A901 的第二份原始半图|[会话](C:/Users/15919/Desktop/论文草稿/画图/Chimera/BACKUP/8DAR/half2.cxs)|[图片](C:/Users/15919/Desktop/论文草稿/画图/Chimera/BACKUP/8DAR/half2.png)|[教程](C:/Users/15919/Desktop/论文草稿/画图/Chimera/BACKUP/8DAR/half2.md)|

## 来源与重放

8DAR v1.2 对应酵母 Ufd1/Npl4/Cdc48 复合物，原制备加入 ATP，EMD-27273 标称 3.0 Å。EMERALD-ID 图 3d 作者坐标来自 Zenodo 数据集的 Figure3/Fig3D.pdb（SHA-256 f19b085a4e7b920a968860aceca97e2b8f73fea09fe1354aef04fc2fbbee6c8e）。GT 取实际严格运行 `487455-cM0IxQaL`，CA2 取 `487455-KK9WB1tm`，分别读取各自的受体、Find 区域与网格和 Match 输出。两份完整半图 gzip、实验元数据与原始作者文件在 `/storage/penghongen/LigandSeek/ligand_finding_v1/figures/8dar/scientific_analysis/public/`，全部原件在 D 盘保留按服务器目录镜像的相同字节。 [RCSB 结构条目](https://www.rcsb.org/structure/8DAR) · [EMDB 原图与半图](https://www.ebi.ac.uk/emdb/EMD-27273) · [原样品研究](https://doi.org/10.1073/pnas.2213703120) · [EMERALD-ID](https://doi.org/10.1016/j.str.2025.07.002) · [作者公开坐标](https://doi.org/10.5281/zenodo.14056520) · [29 个科学原件的路径和 SHA-256](C:/Users/15919/Desktop/论文草稿/画图/画图代码/BACKUP/8DAR/source_reads.json)

原始 EMD-27273 主图的 MRC 存储维度依次对应物理 X、Y、Z；半图依次对应 Z、Y、X。依每份 header 的 maps、mapr、mapc 调整至相同物理格点，保留 1.064 Å 步长、原始数值与原点，裁切后在全部 31 个沉积 ATP 和 27 个作者 ADP 重原子上以三线性插值与已存的逐原子记录复核。体素裁切的三维半开索引为 XYZ [189,212,176] 至 [213,241,201]。显示实验主图用推荐等值 7，半图用同一局部 7 Å 球在各自图中的第 75 百分位。半图来自同一批颗粒的两半，此处用于观察弱信号的可重复性。

A901 的两份正式二值区域分别取 GT blob 0 和 CA2 blob 1。按 F2_blobs.npz 的 blob_index/voxel_offsets 取完整 voxel_index_global_zyx，使用各自 exp.npz 中的 origin 和 voxel_size，按 origin + (index_xyz + 0.5) × voxel_size 转为世界坐标。模型的候选身份为 ADP 和 ATP，两个正式 Match 输出都将 ADP 排第一。作者 ADP 的两个磷中心中靠近沉积 ATP β 磷的是 P，距离 0.191 Å；它与沉积 γ 磷相距 2.813 Å。公开补件中的 A901 作者 ADP 在 @ 链 1 号，是该 Fig3D.pdb 唯一的 ADP。两套严格运行均未提交核苷酸姿态。

在空目录展开 [完整初态的九件材料](C:/Users/15919/Desktop/论文草稿/画图/画图代码/BACKUP/8DAR/native_inputs.zip)，按上表的一次粘贴命令生成初态和四个终态。独立重建后再重开各个 CXS，逐值比对五份网格的数组、原点、步长和相机，逐像素比对 1200 × 900 PNG。[材料包及成员哈希](C:/Users/15919/Desktop/论文草稿/画图/画图代码/BACKUP/8DAR/native_inputs.json) · [重建与重开收据](C:/Users/15919/Desktop/论文草稿/画图/画图代码/BACKUP/8DAR/self_contained_replay.json) · [服务器逐文件归档](C:/Users/15919/Desktop/_codex_worktrees/LigandSeek-ligand-finding/Findings/cases/8dar/scientific_analysis_archive.json)

论文来源、图目录 trace.md 和服务器 `/storage/penghongen/LigandSeek/ligand_finding_v1/figures/8dar/scientific_analysis/trace.md` 使用相同字节。
