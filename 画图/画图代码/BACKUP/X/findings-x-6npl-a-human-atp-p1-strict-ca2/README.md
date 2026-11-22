# X — 预测姿态接近独立结构参照 | 6NPL · A 链 ATP 口袋 · 整图 CA2 · 姿态 1

本页考察 6NPL 的A 链 ATP 口袋。LigandSeek 用 CryoAtom2 受体（CA2）搜索整张图。独立制备的人源 NKCC1（9C0E）含 ATP。以局部受体 Cα 配准到斑马鱼 6NPL 的对应胞质口袋，再比较 LigandSeek 实际选出的 ATP。橙色为实际送交的第 1 名姿态（SDF 样本 9），蓝色为上述参照。以整分子全部重原子在目标地图固定坐标系进行对称等价比较，RMSD 为 2.235 Å，介于 2 和 3 Å。该姿态是模型首选，也是原排名前五中距参照最近的姿态，两者共用本页。几何相近仍不足以证明本样品的化学身份和占有率。

6NPL, A ATP. STRICT-CA2. Orange is actual model rank 1 (SDF sample 9); blue is 9C0E ATP from independent human NKCC1. Fixed-frame, complete heavy-atom symmetric RMSD is 2.235 Å. A cross-sample or same-map computational comparison does not settle chemical identity or occupancy. The top-ranked pose also has the lowest RMSD among the original top five and is shown once.

## 重建科学图版

在本目录运行以下命令。`重建输出/view.png` 是本页的原生图，`view.cxs` 是可编辑的会话。

```powershell
python -B "../findings-x-5wj9-a179-strict-ca2/native_tools/rebuild.py" . "重建输出"
```

[科学记录与原件](<trace.md>) · [生产声明](<scene.json>) · [原生会话](<../../../../Chimera/BACKUP/X/6NPL/findings-x-6npl-a-human-atp-p1-strict-ca2/view.cxs>) · [出版图像](<../../../../Chimera/BACKUP/X/6NPL/findings-x-6npl-a-human-atp-p1-strict-ca2/view.png>)

## 生成候选 PPT

从论文根目录执行下列命令，可依据该页的原生视图、图注和批注得到独立页。[本册目录与发布命令](../README.md)

```powershell
D:/Anaconda/python.exe -X utf8 -B TOOLS/figure_runner/run.py --figure findings-x-6npl-a-human-atp-p1-strict-ca2
```
