# X — 预测姿态接近同图拟合 | 6NPL · B 链 ADP 口袋 · 整图 GT · 姿态 5

本页考察 6NPL 的B 链 ADP 口袋。LigandSeek 用早版去配体受体（GT）搜索整张图。将同图的 EMERALD-ID ADP 模型与整图路线自动选中的 ADP 比较。橙色为实际送交的第 5 名姿态（SDF 样本 22），蓝色为上述参照。以整分子全部重原子在目标地图固定坐标系进行对称等价比较，RMSD 为 0.901 Å，小于 2 Å。首选按模型排名，前五最近姿态的选择用到了参照。几何相近仍不足以证明本样品的化学身份和占有率。

6NPL, B ADP. STRICT-GT. Orange is actual model rank 5 (SDF sample 22); blue is EMERALD-ID same-map ADP. Fixed-frame, complete heavy-atom symmetric RMSD is 0.901 Å. A cross-sample or same-map computational comparison does not settle chemical identity or occupancy.

## 重建科学图版

在本目录运行以下命令。`重建输出/view.png` 是本页的原生图，`view.cxs` 是可编辑的会话。

```powershell
python -B "../findings-x-5wj9-a179-strict-ca2/native_tools/rebuild.py" . "重建输出"
```

[科学记录与原件](<trace.md>) · [生产声明](<scene.json>) · [原生会话](<../../../../Chimera/BACKUP/X/6NPL/findings-x-6npl-b-author-adp-p5-strict-gt/view.cxs>) · [出版图像](<../../../../Chimera/BACKUP/X/6NPL/findings-x-6npl-b-author-adp-p5-strict-gt/view.png>)

## 生成候选 PPT

从论文根目录执行下列命令，可依据该页的原生视图、图注和批注得到独立页。[本册目录与发布命令](../README.md)

```powershell
D:/Anaconda/python.exe -X utf8 -B TOOLS/figure_runner/run.py --figure findings-x-6npl-b-author-adp-p5-strict-gt
```
