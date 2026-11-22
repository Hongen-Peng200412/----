# X — 预测姿态接近同图拟合 | 7BXU · A 链 ADP 口袋 · 整图 GT · 姿态 1

本页考察 7BXU 的A 链 ADP 口袋。LigandSeek 用早版去配体受体（GT）搜索整张图。EMERALD-ID 在 7BXU 同一张图上提出 ADP。此处比较 LigandSeek 从整图选出 ADP 并建模的结果。橙色为实际送交的第 1 名姿态（SDF 样本 2），蓝色为上述参照。以整分子全部重原子在目标地图固定坐标系进行对称等价比较，RMSD 为 1.320 Å，小于 2 Å。首选按模型排名，前五最近姿态的选择用到了参照。几何相近仍不足以证明本样品的化学身份和占有率。 该首选的核糖 C3′ 为 R，化学组分字典（CCD）在这个中心给出 S。

7BXU, A ADP. STRICT-GT. Orange is actual model rank 1 (SDF sample 2); blue is EMERALD-ID same-map ADP. Fixed-frame, complete heavy-atom symmetric RMSD is 1.320 Å. A cross-sample or same-map computational comparison does not settle chemical identity or occupancy. The selected pose has R stereochemistry at ribose C3′; the Chemical Component Dictionary specifies S at this center.

## 重建科学图版

在本目录运行以下命令。`重建输出/view.png` 是本页的原生图，`view.cxs` 是可编辑的会话。

```powershell
python -B "../findings-x-5wj9-a179-strict-ca2/native_tools/rebuild.py" . "重建输出"
```

[科学记录与原件](<trace.md>) · [生产声明](<scene.json>) · [原生会话](<../../../../Chimera/BACKUP/X/7BXU/findings-x-7bxu-a-adp-pose-p1-strict-gt/view.cxs>) · [出版图像](<../../../../Chimera/BACKUP/X/7BXU/findings-x-7bxu-a-adp-pose-p1-strict-gt/view.png>)

## 生成候选 PPT

从论文根目录执行下列命令，可依据该页的原生视图、图注和批注得到独立页。[本册目录与发布命令](../README.md)

```powershell
D:/Anaconda/python.exe -X utf8 -B TOOLS/figure_runner/run.py --figure findings-x-7bxu-a-adp-pose-p1-strict-gt
```
