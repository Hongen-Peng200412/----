# 7WDB 的已知旧中心上的匹配后建模

本实验对应 `@@backup-supp-7wdb-lipid`。采用早版去配体实验受体与早版配体中心。输入身份直接取 density_only-106 原推理逐位点首选。 姿态参考为晚版正式沉积配体坐标。 保留各自的模型自排顺序，在地图坐标中比较所有可见重原子，同时计入对称等价原子。各自独立计算前 1、5、50 名中的最小 RMSD。

| 实例 | 首选 RMSD (Å) | 前五最好名次与 RMSD (Å) | 前 50 最好 (Å) | 首选碳中心不同数／总数 | 前五最佳碳中心不同数／总数 |
| --- | ---: | --- | ---: | ---: | ---: |
| 7wdb-A-907-A1L8M | 7.940 | 第 3，1.620 | 1.210 | 1/1 | 0/1 |

7wdb-A-907-A1L8M 的前五最低 RMSD 姿态中，可判定的 2 处烯键有 1 处几何方向与参考不同。

原始推理与评估保存在 `/storage/penghongen/LigandSeek/ligand_finding_v1/supplement_20261122/match/experiments/7wdb/match-build-union/gt/attempts/489825-01`。位点归属及底层不可变候选来自 `/storage/penghongen/LigandSeek/ligand_finding_v1/experiments/7wdb/strict/gt/attempts/487453-vZ2L8ss9/predictions`。原始比较样本对应的地图、早版与晚版编号可以从本病例输入 provenance.json 追溯。

## 会话及服务器来源

论文视图目录为 `C:/Users/15919/Desktop/论文草稿/画图/Chimera/BACKUP/7WDB-match-build-union-gt`。打开其中的 `initial.cxs` 查看完整模型。逐视角的 PNG、CXS 和中文原生命令教程同名。可从 `C:/Users/15919/Desktop/论文草稿/画图/画图代码/BACKUP/7WDB-match-build-union-gt/模型与位点.json` 按编号关联输入受体、整图、同受体模拟图、旧模型、参考、区域或中心及实际前五模型姿态。

[输入服务器路径与逐件 SHA-256](<C:/Users/15919/Desktop/论文草稿/画图/画图代码/BACKUP/7WDB-match-build-union-gt/source_reads.json>) 保存本图使用的原密度、受体、模拟图、区域点集、原 Match 和姿态来源。原件的逐字节本地镜像位于 `D:/AdaLigand_LigandFinding/server/`。本图材料中的实验整图从压缩原件直接解压。模拟图将冻结数组以 ZYX 轴顺序写成 MRC，首体素中心为元数据 `origin + 0.5 × voxel_size`。区域绘制采用原 Find 体素集合与同一网格，按一体素边界裁切。已知中心路径只绘制早版配体中心。每个显示姿态的重原子坐标均取自原 SDF 的 `sdf_index`。等值水平仅控制显示。

所有化学身份分数来自去立体标记的 Match 表示。另以双方世界坐标重新赋予可判定的碳原子 CIP 标签，逐姿态列出差异；有可判定 C=C 时再比较双键方向。

## 同一病例的输入对照

早版 A907 的并集和二选一均首选晚版 A1L8M。两组选区的第 3 姿态均为 1.62 Å，甘油碳中心与晚版相符，但可判两条脂链烯键中均有一条 E/Z 不同。二选一的第 4 名为 1.616 Å，甘油碳中心方向也不同。
