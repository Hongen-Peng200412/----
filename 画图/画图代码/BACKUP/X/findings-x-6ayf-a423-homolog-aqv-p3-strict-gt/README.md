# X — 预测姿态接近独立结构参照 | 6AYF · A 链 Tyr423 邻近的 ML-SA1 · 整图 GT · 姿态 3

本页考察 6AYF 的A 链 Tyr423 邻近的 ML-SA1。LigandSeek 用早版去配体受体（GT）搜索整张图。6AYF 样品制备时加入 ML-SA1。参考构象来自独立的同源人 TRPML1 结构 5WJ9，以局部蛋白配准到目标口袋。早版没有该配体的坐标。橙色为实际送交的第 3 名姿态（SDF 样本 5），蓝色为上述参照。以整分子全部重原子在目标地图固定坐标系进行对称等价比较，RMSD 为 1.517 Å，小于 2 Å。首选按模型排名，前五最近姿态的选择用到了参照。几何相近仍不足以证明本样品的化学身份和占有率。 橙色标出沉积受体的参照侧链。

6AYF, A Tyr423 ML-SA1. STRICT-GT. Orange is actual model rank 3 (SDF sample 5); blue is ML-SA1 (AQV) transferred from homologous 5WJ9. Fixed-frame, complete heavy-atom symmetric RMSD is 1.517 Å. A cross-sample or same-map computational comparison does not settle chemical identity or occupancy.

## 重建科学图版

在本目录运行以下命令。`重建输出/view.png` 是本页的原生图，`view.cxs` 是可编辑的会话。

```powershell
python -B "../findings-x-5wj9-a179-strict-ca2/native_tools/rebuild.py" . "重建输出"
```

[科学记录与原件](<trace.md>) · [生产声明](<scene.json>) · [原生会话](<../../../../Chimera/BACKUP/X/6AYF/findings-x-6ayf-a423-homolog-aqv-p3-strict-gt/view.cxs>) · [出版图像](<../../../../Chimera/BACKUP/X/6AYF/findings-x-6ayf-a423-homolog-aqv-p3-strict-gt/view.png>)

## 生成候选 PPT

从论文根目录执行下列命令，可依据该页的原生视图、图注和批注得到独立页。[本册目录与发布命令](../README.md)

```powershell
D:/Anaconda/python.exe -X utf8 -B TOOLS/figure_runner/run.py --figure findings-x-6ayf-a423-homolog-aqv-p3-strict-gt
```
