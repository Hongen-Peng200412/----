# BGT1 两项甾醇身份修订和同图保留的对照

人源甜菜碱/GABA 转运体 BGT1 的 9LNM（GABA 复合物，EMD-63236，2.67 Å）和 9LNO（向内开放，EMD-63238，3.15 Å）都在 v1.0 至 v2.0 修订时把一处胆固醇半琥珀酸酯（Y01）改为胆固醇（CLR），各自另一处保留 Y01。图集稳定名为 `@@backup-bgt1-sterol-revisions`。两个修订位点的二选一模型都选中后版 CLR；两处保留 Y01 的对照同样偏向 CLR。[9LNM 修订](https://www.rcsb.org/versions/9LNM) · [9LNO 修订](https://www.rcsb.org/versions/9LNO)

## 身份修订、同图对照与模型的判别范围

| 样品及原位人工记录（作者链 A） | 全图考察名次 / 原始区域号 | 候选覆盖 / 实例覆盖 | 二选一原始分数 CLR / Y01 | 旧 Y01 半琥珀酸端达到作者等值面的原子 |
| --- | --- | --- | --- | --- |
| 9LNM，Y01 702 → CLR 702 | 4 / 3 | 99.26% / 40.24% | 2.734375 / 1.9609375 | 0/7 |
| 9LNM，Y01 701 → Y01 703 | 3 / 2 | 87.68% / 61.94% | 6.0 / 5.46875 | 6/7 |
| 9LNO，Y01 701 → CLR 702 | 3 / 2 | 93.37% / 51.21% | 4.0 / 3.28125 | 6/7 |
| 9LNO，Y01 702 → Y01 701 | 1 / 0 | 78.74% / 66.18% | 5.25 / 4.3125 | 7/7 |

本表使用早版去配体受体的整图 Find 结果。配对采用两个方向覆盖各至少 30% 的既定规则，分别以候选和参考实例的体素数作分母。9LNM 三身份全集在修订位点的排序为 GABA（ABU）3.828125、CLR 2.75、Y01 1.9609375，在保留 Y01 的位点依次为 CLR 5.96875、Y01 5.4375、ABU 4.8125。9LNO 全集本身就是 CLR 和 Y01。两图使用 CryoAtom2 受体时都没有达标区域与修订位点配对。冻结宽队列中修订区域均为 `selected=false`，本例引用的是实际已给出的逐区域身份评分，未运行配体姿态建模。

按完整真值实例作分母，两修订位点分别为第 4/7 和第 3/3 个，均在 100% 的实例预算内。按参考评估合格实例计费，Match 的相应位置为 4/3 和 3/2，都需用到 200% 档。以上结果描述给定输入和预算下对具体位点的偏好。四个位置在二选一中方向完全相同，保留对照显示模型在两张图中存在 CLR 偏好。

## 从实验主图核对半琥珀酸端

两份原图的作者等值面分别为 0.351 和 0.438。Y01 的共享氧 OAW 连至 CAY；按沉积 CCD 键表，额外的七个重原子是 CAY、OAG、CAM、CAL、CAX、OAH、OAF。在旧 v1.0 重原子坐标上，对各自原生主图作三线性插值，并按同一等值面检查同图的修订与保留位点。9LNM 的旧端基为 0/7，对照为 6/7，说明该图在旧姿态的端基处仅有较弱信号。9LNO 为 6/7 与 7/7，原图在旧目标端基的大部分坐标处亦有信号。两版人工坐标自身也发生移动；按晚版保留 Y01 的坐标重算，达到阈值的端基分别仅 1/7、3/7。点上密度可帮助检查具体姿态，无法单独确证样品中的化学身份。公开的 v2.0 记录提供作者的修订身份，其化学鉴定依据在修订说明中未交代。[EMD-63236](https://www.ebi.ac.uk/emdb/EMD-63236) · [EMD-63238](https://www.ebi.ac.uk/emdb/EMD-63238)

## 冻结原件与内部编号

服务器根为 `/storage/penghongen/LigandSeek/ligand_finding_v1`。输入为 `inputs/{9lnm,9lno}/{experiment.map.gz,old.cif,reference.cif,provenance.json,sites.json}`。完整主图从服务器原压缩文件解压，地图依照各自文件头的原点、轴和步长显示。它们是本实验使用的归档主图，尚未对修订日前后两份历史主图逐字节比较。实际模型受体取相应冻结尝试中 `predictions/run.json` 所指的 `prepared/receptor.cif`。实验根目录为 `experiments/<pdb>/<实验名>/<受体>/attempts/<内部编号>/`。

| 样品 | 实验名 | 早版去配体编号 | CryoAtom2 编号 |
| --- | --- | --- | --- |
| 9LNM | strict-pair，指定两候选 | 487455-EoQoF4Xi | 487455-UDf4GFWe |
| 9LNM | strict，三候选 | 487455-JUWokZJW | 487455-SaOwdRaq |
| 9LNO | strict，两候选 | 487455-pZurSFV8 | 487455-hXNzrBbJ |

从 `predictions/find/blobs/F2_blobs.npz` 提取图中每个区域全部原始体素，匹配同次 `predictions/find/inputs/density/<pdb>/exp.npz` 的世界几何；区域 0、2、3 等编号仅在本次运行的上下文中有意义。用 `evaluation/reference_geometry.npz` 逐个核对修订版重原子的名字和坐标，再对应 `evaluation/reference.json` 和 `evaluation/accounting.json` 的实际实例、区域和考察名次。模型身份得分取 `predictions/match.json` 中真正使用的候选 SMILES 次序。论文图代码和科学收据位于本地 `画图/画图代码/BACKUP/BGT1/`，两份初始 CXS 及四份可重开的终态分别位于 `画图/Chimera/BACKUP/BGT1/{9lnm,9lno}/`。服务器同文说明为 `figures/bgt1/trace.md`，本地源说明为 `追溯文档/source/BGT1-甾醇身份修订.md`。