# 8PQV 原件、处理步骤与验证

1. 使用 `/storage/penghongen/LigandSeek/ligand_finding_v1/inputs/8pqv/` 的实验图、v1.1/v2.0 完整坐标、登记位点及 GT/CA2 两份模型输入。正式推理结果位于同一根目录的 `experiments/8pqv/strict/gt/attempts/489825-yDvlAjRA/` 和 `experiments/8pqv/strict/ca2/attempts/489825-hnTbp1E5/`。从服务器逐文件核验 SHA-256，再取 D 盘原件镜像。此次 35 件原件的服务器绝对路径、对应镜像及摘要见[输入清单](source_reads.json)。

2. 以 v1.1/v2.0 的模型 1、作者链、残基号、组分、原子名和元素匹配重原子，忽略 H/D 与次选分构象。核对后版四个核苷酸的重原子名称、个数、中心及评估 `reference_geometry.npz` 的实际坐标，并核对蛋白共同重原子。作者修订说明保存在后版 mmCIF，见[版本记录](https://www.rcsb.org/versions/8PQV)。

3. 原始主图解压后 SHA-256 为 `5ca59e3795baf4a3d1a85bd6d4a3f8f57e6a3744db5c00158d7d6ff0251f8a24`。按 MRC 的 XYZ 原点、轴序与原图格距，在每个核苷酸可见重原子的坐标轴范围外扩 10 Å，在原始整数格点上裁片。实验图首个格点为世界 (0,0,0) Å，格距 1.059 Å；裁片保留原值。从原始图三线性插值取得每个重原子处的密度，高于或等于 EMDB 推荐等值 0.013 的计入比例。[主图说明](emdb-metadata.xml) · [逐原子及裁片证据](scientific_receipt.json)

4. Find 按正式 F2_blobs.npz 中的原始区域编号从 voxel_offsets/voxel_index_global_zyx 切取体素，再与该实例在同次网格的参考体素求交。交集、双向覆盖、中心逐一对照正式评估。二值掩码中第一个体素的世界 XYZ 中心为网格 origin 加 (lower_index_xyz + 0.5) × voxel_size。最近预测体素中心距离用同一坐标系的欧氏距离计算。

5. 从正式 Match 输出及候选登记取得 ADP、ANP、ATP 对应分数，核对最高分分子的模型 SMILES。仅在身份正确的 A4701 把模型排名、样本号和 SDF 记录核对，按记录原样提取姿态。ADP 在原世界系计算对称等价重原子 RMSD，允许同一磷酸上的末端氧互换。按分子图对应，把 SDF 坐标和后版坐标放入同一化学图，三维重新指定手性并比较四个核糖碳。逐原子误差、碱基、糖及磷酸端分组 RMSD 与四个手性标签见[数值原件](scientific_receipt.json)。

6. Walker A 型口袋最近距离取后版 A 链的序列模式 [AG]xxxxGK[ST]，在坐标中量各段保守 Lys 的 NZ 到每个核苷酸磷原子的最短欧氏距离。[记录](pocket_motifs.json)每个位点按距离升序保存前两段，每项依次是距离 Å、模式起点编号、Lys 编号、模式末位编号、序列。

7. 每个条件分别内嵌旧版、新版、实际受体及四个位点的实验图裁片、Find 掩码、参考掩码和 A4701 预测姿态。依据同一位点后版重原子主轴为两个条件选用相同视角与比例。原图网格只显示核苷酸 2.6 Å 范围，其数组完整保存在 CXS。绿色 Find 区域完整显示。用[GT 原生命令](gt-commands.json)和[CA2 原生命令](ca2-commands.json)从空白会话构建各自初始 CXS，再从初始会话独立生成各最终视角。

8. 临时裁片、二值掩码和原样抽取的 SDF 收在[制图输入压缩包](native_inputs.zip)。压缩成员逐件校验 SHA；[路径映射](native_inputs.json)保存了原命令临时地址、入包成员、模型编号，完整 CIF 和受体可按映射从 D 盘/服务器原样镜像加载。已有初始和最终 CXS 全部内嵌地图，可以直接重开。

9. [GT 重开记录](gt-reopening.json)、[CA2 重开记录](ca2-reopening.json)由独立 ChimeraX 进程产生。2 份初始、9 份最终会话逐个读出 12 张图的完整数组，核对形状 ZYX、字节 SHA、世界原点及 XYZ 步长。9 幅原生导出 PNG 的 1200×900 RGB 与重开导出逐像素一致。八图对照仅缩放排版已有原生 PNG，CA2 第 2 姿态在独立教程中展示。

10. 推理正式运行命令由病例的 [strict 实验日志](<C:/Users/15919/Desktop/_codex_worktrees/LigandSeek-ligand-finding/Findings/cases/8pqv/strict.md>) 保存。科学成图的文件清单和压缩成员验证单独保存在本目录。
