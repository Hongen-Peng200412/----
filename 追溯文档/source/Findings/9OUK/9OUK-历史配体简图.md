# 9OUK 历史配体简图的科学来源

GT 整图仅提供一种骨架。首选在 C17 保留 S 构型，距晚版 1.751 Å；早版为 2.663 Å。 该图使用 EMD-70867 与登记实例 9ouk-D-1-A1CEK。输入条件为整图从实际预测区域定位并匹配身份，受体为 GT。固定实验图坐标中的 RMSD 与具体手性解释保留在原始科学报告。来源 [早版 1.3](https://files-versioned.wwpdb.org/pdb_versioned/data/entries/ou/pdb_00009ouk/pdb_00009ouk_xyz_v1-3.cif.gz) · [晚版 2.0](https://files-versioned.wwpdb.org/pdb_versioned/data/entries/ou/pdb_00009ouk/pdb_00009ouk_xyz_v2-0.cif.gz)。

**图中坐标。** 左右两侧使用完整早、晚人工沉积结构。上方局部在早版视图中叠加同一位置的晚版沉积配体，便于查看姿态修订。下方从右侧晚版全景的同一物理窗口放大，保留晚版受体与配体，额外只显示实际排名第 1 的预测姿态 #6。四幅共用正交相机方向。灰白受体保持全模型丝带并设为 55% 透明，配体不透明。橙色表示早版，蓝色表示晚版，青绿色表示预测。局部只调整相机中心和放大倍数。

从终态原生会话中导出的 27 个早版重原子和 27 个晚版重原子逐坐标与原始 CIF 相符。实际显示的采样编号为 15，原 SDF 编号为 15；导出的 27 个预测重原子在固定坐标中与该份原 SDF 的最大差为 0.000707 Å，处于 PDB 导出精度内。原件是 /storage/penghongen/LigandSeek/ligand_finding_v1/experiments/9ouk/strict/gt/attempts/487453-Wd7ua7MY/predictions/build/1/poses.sdf 和 /storage/penghongen/LigandSeek/ligand_finding_v1/experiments/9ouk/strict/gt/attempts/487453-Wd7ua7MY/predictions/build/1/ranking.json。原始 Build 实参见 /storage/penghongen/LigandSeek/ligand_finding_v1/experiments/9ouk/strict/gt/attempts/487453-Wd7ua7MY/predictions/build/1/scientific_input.json。[坐标核验](<C:/Users/15919/Desktop/论文草稿/画图/画图代码/BACKUP/历史配体简图/9ouk/coordinate_checks.json>).

**原图、模拟图与复开。** 正式初始会话是 [initial.cxs](<C:/Users/15919/Desktop/论文草稿/画图/Chimera/BACKUP/历史配体简图/9ouk/initial.cxs>). 同目录的四份终态已内嵌原实验整图及实际输入受体的模拟图。已核对五份会话中整图与模拟图的完整体素数组和网格，四份原生 PNG 与终态重开截图逐像素相同。模拟密度服务器数组为 /storage/penghongen/LigandSeek/ligand_finding_v1/experiments/9ouk/strict/gt/attempts/487453-Wd7ua7MY/prepared/sim.npy，配套网格元数据为 /storage/penghongen/LigandSeek/ligand_finding_v1/experiments/9ouk/strict/gt/attempts/487453-Wd7ua7MY/prepared/sim.npz。在需要从原件重新转换时，将 float32 密度数组去除单通道轴，保持 ZYX 排列，用元数据 voxel_size 写入 MRC 采样间距，并用 origin + 0.5 × voxel_size 写入首体素中心。教程从正式内嵌会话开始即可复做全部视角。[复开与体素签收](<C:/Users/15919/Desktop/论文草稿/画图/画图代码/BACKUP/历史配体简图/9ouk/reopening.json>).

原实验的服务器科学说明为 /storage/penghongen/LigandSeek/ligand_finding_v1/figures/9ouk-strict/trace.md。图面相机、模型编号和原来源见 [panels.json](<C:/Users/15919/Desktop/论文草稿/画图/画图代码/BACKUP/历史配体简图/9ouk/panels.json>). 四图和每幅原生教程在 [病例目录](<C:/Users/15919/Desktop/论文草稿/画图/Chimera/BACKUP/历史配体简图/9ouk>).
