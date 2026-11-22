# 8YYX 位点与图像来源

1. 服务器实验目录为 `/storage/penghongen/LigandSeek/ligand_finding_v1/experiments/8yyx/strict/`。GT 和 CA2 分别读取成功运行的 `predictions/run.json` 确认实际受体，取 `F2_blobs.npz` 的 0 号区域，按其偏移切分 `voxel_index_global_zyx`。晚版完整坐标和评估 `reference_geometry.npz` 的 28 个可见原子按 CCD 名逐个核对。逐文件 SHA-256 和 D 盘原样镜像见[原件清单](source_reads.json)。
2. 输入图为服务器 `inputs/8yyx/experiment.map.gz`。解压后 SHA-256 为 `7c2d7725af4af6cd1c9e61213479fab2e9016b853447d82ea627a8aa964223d2`。公开元数据的主图等值为 0.35；下载时保存了[原 XML](emdb-metadata.xml)，SHA-256 为 `6963cbafb6dacd2672ed7226bb8aa1fad21488b3a80a510f01ece1be8868f953`。[EMDB 原件](https://ftp.ebi.ac.uk/pub/databases/emdb/structures/EMD-39682/header/emd-39682-v30.xml)
3. 受体输入和晚版配体均保留原地图坐标。以晚版 CLR 重原子中心附近的 Cα 量化两版骨架差别，使用原位坐标差的平方均值开方。原图以原文件头轴序还原 ZYX，以原点、体素尺寸对晚版坐标作三线性插值。未检验每个早期公开图体素是否与本次输入一致。
4. 候选与参考掩码分别在各次运行的 `exp.npz` 网格上求交。制图将各组整数 ZYX 体素写入有一圈零值边界的二值局部网格。原点为 `origin + (first_index_xyz + 0.5) × voxel_size`，步长 1 Å。不同受体的预测掩码及局部参考掩码都可在内嵌会话中单独开关。掩码及原图数组的摘要、原点、步长见[科学计算记录](scientific_receipt.json)。
5. [原生命令](commands.json)的 `initial` 加载九个材料，内嵌完整实验图和二值掩码。其余三组都从同一个初始会话出发，原生设定颜色、等值、裁剪和相机，1200 × 900 导出。局部两图共享晚版 CLR 的主轴相机；历史图的横轴沿两个配体质心的连线。命令中的临时路径是当时的构建路径，持久化的[初始会话](C:/Users/15919/Desktop/论文草稿/画图/Chimera/BACKUP/8YYX/initial.cxs)本身可独立重开。三份教程内提供可以直接执行的命令。
6. 从正式存放目录独立重开全部四份 CXS，逐一读取图和四个掩码的全部网格字节；再按相同相机导出三个最终视角。三张 PNG 和重开后像素逐一相同。[重开记录](reopening.json)


## 从原件重新装载初始会话

[制图材料压缩包](native_inputs.zip)保存当时实际加载的裁片、掩码或单构象 SDF。每个成员均与原生会话实际读取的输入逐字节核对。完整存档坐标、实际受体及整幅实验图继续按服务器原件追溯，占用大空间的原件不重复入包。打开[输入路径映射](native_inputs.json)，把原生命令组 `initial` 中的临时输入替换为包内同名文件；其余条目按该映射读取 D 盘服务器原样镜像，整幅主图按说明解压。
