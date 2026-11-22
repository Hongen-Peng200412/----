# 7U6Y 制图原件与空间验证

1. 服务器实验根 `/storage/penghongen/LigandSeek/ligand_finding_v1` 下，`inputs/7u6y/` 中有原始主图、两版坐标、配置、预登记位点及溯源。正式 GT 产物位于 `experiments/7u6y/strict/gt/attempts/487453-adYR3F8Y/`，CA2 位于 `experiments/7u6y/strict/ca2/attempts/487453-jOi5s0sQ/`。逐件核验服务器 SHA-256 后取 D 盘同路径镜像。[38 件输入和推理原件](source_reads.json)

2. 初版坐标为 7U6Y v1.0，后版为 v2.1。以模型号 1、作者链、残基号、化学组分、原子名和元素匹配重原子，保留主替代构象。按每个后版 ATP 的 CCD 顺序核对 reference_geometry.npz 的 31 个原子名、可见掩码和世界 XYZ。每个位点及邻近蛋白见[科学记录](scientific_receipt.json)。

3. 使用实验主图解压后的 SHA-256 `f2fa6f1dc32990950ec53fc240369060ef059f4387311e5b64ba95f6520ff68c`。2023 年 1 月的快照在坐标的主要修订之后，哈希与本次输入相同。[历史比较](historical_map.json) · [EMDB 原始元数据](emdb-metadata.xml)

4. 本图 MRC 的 MAPC/MAPR/MAPS = 3/2/1，列行层起点是 49、75、75，header.origin 为零。按物理轴排列后的起点为 (75,75,49)，体素步长约 1.399 Å。原始实验图首格点为 (104.925,104.925,68.551) Å。把磁盘的层行列数组转为 ZYX，各位点按重原子在三轴范围外扩 10 Å 切取原始整数格点，保留密度值。每个原子处的作者等值检查用三线性插值。将未经变换的原 MRC 直接载入独立 ChimeraX 并取全部体素哈希、原点与 XYZ 步长，验证裁片使用的物理坐标。[原图坐标独立验证](raw_map_frame.json)

5. 从正式 F2_blobs.npz 的索引切取每个区域的完整 ZYX 整数体素，按同次参考掩码求交并对照 find_facts.npz。实际 Find 体素中心是 origin + (index_xyz + 0.5) × voxel_size。每个二值掩码裁片在边界额外保留一圈空体素。所有整数交集、两向覆盖率及实际选入标记均在[计算结果](scientific_receipt.json)。

6. 从被选去建模的实际 poses.sdf 提取指定记录，检查 ranking.json 的自排次序及 candidates.json 的样本号与 SDF 索引。按共价连接的重原子映射并枚举同磷酸上的末端氧等价交换，在原始世界系比较预测与 31 个参考重原子。把各构象坐标放在精确后版 ATP 化学图上重新指定三维 CIP，而后比较参考与预测的 C1′、C2′、C3′、C4′。前五、前五十按正式评估的参考 RMSD 取最小者。逐原子误差、分组及不同手性均可在科学记录查看。

7. 未归属区域对照使用同一研究另一构象 7U24 的原始沉积坐标。[公开来源和 SHA](pocket_comparator_source.json) 核实压缩及解压字节。在 7U24 的 GBM 近邻 8、12 或 20 Å 半径以及全 SUR1 上按作者链 E、残基号、残基名和 Cα 配准 7U6Y，投影 33 个格列本脲重原子。另以同序列 Kir 链配对及局部 Cα 配准，检查 7U24 非 ATP 位点对各候选的位置关系。[逐候选几何](unassigned_pocket_check.json)

8. 每个终态由[GT 初始会话](<C:/Users/15919/Desktop/论文草稿/画图/Chimera/BACKUP/7U6Y/gt-initial.cxs>)与[原生命令](gt-commands.json)建立。负例 CA2 的候选数为零。图中阳性来自 GT。蓝棒为后版实例、灰网为作者 1.0 等值主图（仅显示参考 ATP 2.6 Å 内）、绿色为完整预测区。E1601 的橙棒分别显示模型首选、前五最佳和五十姿态最佳，三图固定相机及比例。

9. [制图输入压缩包](native_inputs.zip)按原样保存局部实验图、体素掩码及构象记录。[输入映射](native_inputs.json)记有原始加载路径、成员、模型号及 SHA。全尺寸坐标和实际受体从已核对的服务器镜像读取，所有最终 CXS 已内嵌地图。[独立重开核验](gt-reopening.json)逐个检查一份初始和五份最终 CXS，核对 9 个内嵌数组的值、形状、原点及步长。五幅 1200×900 PNG 在重开后逐像素相同。

10. 正式推理命令保存在[病例 strict 日志](<C:/Users/15919/Desktop/_codex_worktrees/LigandSeek-ligand-finding/Findings/cases/7u6y/strict.md>)，本目录中的命令服务于科学检查和制图。
