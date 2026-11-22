# 5JZC 追溯

1. 实际输入来自 `/storage/penghongen/LigandSeek/ligand_finding_v1/inputs/5jzc/`。实验原件的服务器绝对路径、逐件 SHA-256 和 D 盘同路径原样镜像见[清单](source_reads.json)。原始主图解压 SHA-256 为 `ada2951e315e99b8f2cf8855010867b6bfdc7e1cc451f06d242efbba52ae17c7`。

2. 后版 5NP7 v1.5 的每个作者链、编号和组分在存档坐标中取可见重原子；其原子名和世界坐标逐项对照正式评估的 reference_geometry.npz。三线性插值计数使用 EMDB XML 的主图作者等值 0.16。[原 XML](emdb-metadata.xml) [EMDB 源](https://ftp.ebi.ac.uk/pub/databases/emdb/structures/EMD-8183/header/emd-8183-v30.xml)

3. 实验图裁片包围后版配体各坐标轴范围并外扩 10 Å，以原始整数格点的下界向下、上界向上取整。按 MRC 头轴序、世界原点和体素尺寸换算。保留原始数值和采样，每个裁片记录半开区间整数下界、上界、字节摘要及世界原点。

4. 每个候选由 F2_blobs.npz 中的 blob_index 及 voxel_offsets 找到，voxel_index_global_zyx 给出整数体素。在同一次运行网格上与可见参考 mask 的整数体素求交。二值展示版外留一圈空体素，首个体素中心取 origin + (lower_index_xyz + 0.5) × voxel_size。每个条件用正式 run.json 指定的实际受体。

5. Build 面板按正式评估中给出的样本编号与模型自排次序比对 ranking.json、candidates.json。按分子结束标记从同一次正式 poses.sdf 取对应记录的完整字节，只内嵌身份正确且 <3 Å 的首选或前五最佳；两者不同时，默认橙色显示前五最佳，教程说明真实名次和另一个可切换的模型。

6. 每个受体条件独立建立初始会话，其中含前后版完整坐标、该次推理真实受体、所有命中实例的原始局部实验图、预测及参考掩码，以及达到展示条件的原样姿态。最终面板都由初始会话和 ChimeraX 原生命令生成，相机朝向按该位点晚版配体主轴固定；候选伸至配体视野之外时，扩大画幅以包含整个预测区域。读取范围、网格 SHA 与位点计算见[科学记录](scientific_receipt.json)。

7. 按后版可见重原子的 CCD 原子名分组，在世界 XYZ 坐标中对每个预测体素中心建最近邻索引，逐原子保存到该索引的最短欧氏距离。表内阈值为 ≤1.0 Å，仅用于解释预测区域覆盖的基团。[逐原子距离](region_atom_support.json)

8. 从参考实例 atoms、bonds 重建化学形式图，把原 SDF 中的重原子与之枚举所有非手性子图对应，选世界坐标距离最小的对应，分别计算全分子、环原子和剩余原子的 RMSD。对坐标重建的三维 R/S 用 RDKit CIP 标签比较，按 CCD 原子名报告，并与存档组分或登记 CCD 带手性 SMILES 交叉核对。[构象及逐中心复算](pose_checks.json)

9. CA2 的[原生命令](ca2-commands.json)和[模型编号](ca2-models.json)保留全部视角。命令内材料的临时路径是成图时的路径。重用时可直接打开[内嵌的初始会话](C:/Users/15919/Desktop/论文草稿/画图/Chimera/BACKUP/5JZC/ca2-initial.cxs)，逐图教程仅使用内部模型编号。

10. 从正式目录独立重开 CA2 全部 CXS，逐幅比较内嵌数组的形状、全部体素 SHA-256、世界原点和步长。最终图像和相同窗口导出的 PNG 逐像素比较。[重开检查](ca2-reopening.json)

11. GT 的[原生命令](gt-commands.json)和[模型编号](gt-models.json)保留全部视角。命令内材料的临时路径是成图时的路径。重用时可直接打开[内嵌的初始会话](C:/Users/15919/Desktop/论文草稿/画图/Chimera/BACKUP/5JZC/gt-initial.cxs)，逐图教程仅使用内部模型编号。

12. 从正式目录独立重开 GT 全部 CXS，逐幅比较内嵌数组的形状、全部体素 SHA-256、世界原点和步长。最终图像和相同窗口导出的 PNG 逐像素比较。[重开检查](gt-reopening.json)

附加的 [F600 占位比较](f600-receptor-commands.json) 从同一个 CA2 初始会话出发。模型 #1 早期存档的四个残基已按作者链、残基号、原子名逐点核对实际 GT 受体的原位坐标，模型 #3 直接取实际 CA2 受体。用两份正式受体的蛋白重原子生成独立最近邻表，将其与 #2 中同一可见 ANP 逐点比较。ANP 全原子 RMSD 按各磷原子允许的末端氧等价互换复算，CIP 比较只采用核糖的四个手性碳。[重开及原图数组核验](f600-receptor-reopening.json) [受体坐标距离](receptor_distances.json)


## 从原件重新装载初始会话

[制图材料压缩包](native_inputs.zip)保存当时实际加载的裁片、掩码或单构象 SDF。每个成员均与原生会话实际读取的输入逐字节核对。完整存档坐标、实际受体及整幅实验图继续按服务器原件追溯，占用大空间的原件不重复入包。打开[输入路径映射](native_inputs.json)，把原生命令组 `initial` 中的临时输入替换为包内同名文件；其余条目按该映射读取 D 盘服务器原样镜像，整幅主图按说明解压。
