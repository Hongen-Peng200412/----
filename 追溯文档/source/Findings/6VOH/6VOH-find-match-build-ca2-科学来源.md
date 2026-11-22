# 6VOH 的整图定位与身份匹配后建模

本实验对应 `@@backup-supp-6voh-adp`。采用序列和整图生成的 CA2 受体。Find 区域、编号、实际中心与原 strict/ca2 Match 分数原样复用，Build 逐个接续原首选身份。 姿态参考为同图 EMERALD-ID 作者所示替代配体坐标，仅 A 链的示例有坐标支持。 保留各自的模型自排顺序，在地图坐标中比较所有可见重原子，同时计入对称等价原子。各自独立计算前 1、5、50 名中的最小 RMSD。

| 实例 | 首选 RMSD (Å) | 前五最好名次与 RMSD (Å) | 前 50 最好 (Å) | 首选碳中心不同数／总数 | 前五最佳碳中心不同数／总数 |
| --- | ---: | --- | ---: | ---: | ---: |
| 6voh-A-601-ATP | 4.068 | 第 4，3.947 | 3.562 | 0/4 | 0/4 |



原始推理与评估保存在 `/storage/penghongen/LigandSeek/ligand_finding_v1/supplement_20261122/match/experiments/6voh/find-match-build/ca2/attempts/489825-01`。位点归属及底层不可变候选来自 `/storage/penghongen/LigandSeek/ligand_finding_v1/experiments/6voh/strict/ca2/attempts/487453-CEmzPw6I/predictions`。同图作者模型检验与此身份解释的几何相容性。后期沉积身份保持原记录，其他拷贝只用于对照。

## 会话及服务器来源

论文视图目录为 `C:/Users/15919/Desktop/论文草稿/画图/Chimera/BACKUP/6VOH-find-match-build-ca2`。打开其中的 `initial.cxs` 查看完整模型。逐视角的 PNG、CXS 和中文原生命令教程同名。可从 `C:/Users/15919/Desktop/论文草稿/画图/画图代码/BACKUP/6VOH-find-match-build-ca2/模型与位点.json` 按编号关联输入受体、整图、同受体模拟图、旧模型、参考、区域或中心及实际前五模型姿态。

[输入服务器路径与逐件 SHA-256](<C:/Users/15919/Desktop/论文草稿/画图/画图代码/BACKUP/6VOH-find-match-build-ca2/source_reads.json>) 保存本图使用的原密度、受体、模拟图、区域点集、原 Match 和姿态来源。原件的逐字节本地镜像位于 `D:/AdaLigand_LigandFinding/server/`。本图材料中的实验整图从压缩原件直接解压。模拟图将冻结数组以 ZYX 轴顺序写成 MRC，首体素中心为元数据 `origin + 0.5 × voxel_size`。区域绘制采用原 Find 体素集合与同一网格，按一体素边界裁切。已知中心路径只绘制早版配体中心。每个显示姿态的重原子坐标均取自原 SDF 的 `sdf_index`。等值水平仅控制显示。

所有化学身份分数来自去立体标记的 Match 表示。另以双方世界坐标重新赋予可判定的碳原子 CIP 标签，逐姿态列出差异；有可判定 C=C 时再比较双键方向。

## 同一病例的输入对照

A601 的两项输入分别使用 CA2 全图 Find 中心和早版受体旧中心。两者均实选 ADP。相对同图作者参考，CA2 首选/前五为 4.068/3.947 Å，早版为 2.250/2.177 Å。两份首选的四个核糖碳中心方向均与作者坐标相同。

CA2 全图与早版受体旧中心同时变更受体、中心和匹配模型，两个数值无法分解各因素贡献。
