# X — 与其他结构的磷脂位置重合 | 8SUR · 外部结构 A1003 磷脂的头部与一条尾链 · 整图 CA2

本页考察 8SUR 的外部结构 A1003 磷脂的头部与一条尾链。LigandSeek 用 CryoAtom2 受体（CA2）搜索整张图。检查登记配体以外的区域时，区域 11 与按邻近蛋白配准的 6QP6 的 A 链 1003 位 P1O 相邻。排除蛋白附近的体素后，原图两半之间的密度相关为 0.899。蓝色是参照坐标，绿色是这一条件的正式区域。这条酰基链与同一外部磷脂的相邻区域属于同一分子，不能把每个掩膜计为一份脂质。

8SUR, A1003 lipid head and tail. STRICT-CA2. Post-hoc region 11 overlaps protein-registered comparison coordinates from 6QP6 chain A residue 1003 (P1O). The half-map correlation outside the protein is 0.899. This tests spatial recurrence and does not chemically identify every feature.

## 重建科学图版

在本目录运行以下命令。`重建输出/view.png` 是本页的原生图，`view.cxs` 是可编辑的会话。

```powershell
python -B "../findings-x-5wj9-a179-strict-ca2/native_tools/rebuild.py" . "重建输出"
```

[科学记录与原件](<trace.md>) · [生产声明](<scene.json>) · [原生会话](<../../../../Chimera/BACKUP/X/8SUR/findings-x-8sur-posthoc-10-strict-ca2/view.cxs>) · [出版图像](<../../../../Chimera/BACKUP/X/8SUR/findings-x-8sur-posthoc-10-strict-ca2/view.png>)

## 生成候选 PPT

从论文根目录执行下列命令，可依据该页的原生视图、图注和批注得到独立页。[本册目录与发布命令](../README.md)

```powershell
D:/Anaconda/python.exe -X utf8 -B TOOLS/figure_runner/run.py --figure findings-x-8sur-posthoc-10-strict-ca2
```
