# X — 预测姿态接近独立结构参照 | 7BXU · A 链 ATP 口袋 · 整图 CA2 · 姿态 1

本页考察 7BXU 的A 链 ATP 口袋。LigandSeek 用 CryoAtom2 受体（CA2）搜索整张图。按对应亚基蛋白配准独立样品 7JM7 中的 ATP，比较整图定位、Match 选 ATP 后得到的真实构象。橙色为实际送交的第 1 名姿态（SDF 样本 2），蓝色为上述参照。以整分子全部重原子在目标地图固定坐标系进行对称等价比较，RMSD 为 0.917 Å，小于 2 Å。该姿态是模型首选，也是原排名前五中距参照最近的姿态，两者共用本页。几何相近仍不足以证明本样品的化学身份和占有率。

7BXU, A ATP. STRICT-CA2. Orange is actual model rank 1 (SDF sample 2); blue is 7JM7 ATP transferred by the local protein. Fixed-frame, complete heavy-atom symmetric RMSD is 0.917 Å. A cross-sample or same-map computational comparison does not settle chemical identity or occupancy. The top-ranked pose also has the lowest RMSD among the original top five and is shown once.

## 重建科学图版

在本目录运行以下命令。`重建输出/view.png` 是本页的原生图，`view.cxs` 是可编辑的会话。

```powershell
python -B "../findings-x-5wj9-a179-strict-ca2/native_tools/rebuild.py" . "重建输出"
```

[科学记录与原件](<trace.md>) · [生产声明](<scene.json>) · [原生会话](<../../../../Chimera/BACKUP/X/7BXU/findings-x-7bxu-a-atp-pose-p1-strict-ca2/view.cxs>) · [出版图像](<../../../../Chimera/BACKUP/X/7BXU/findings-x-7bxu-a-atp-pose-p1-strict-ca2/view.png>)

## 生成候选 PPT

从论文根目录执行下列命令，可依据该页的原生视图、图注和批注得到独立页。[本册目录与发布命令](../README.md)

```powershell
D:/Anaconda/python.exe -X utf8 -B TOOLS/figure_runner/run.py --figure findings-x-7bxu-a-atp-pose-p1-strict-ca2
```
