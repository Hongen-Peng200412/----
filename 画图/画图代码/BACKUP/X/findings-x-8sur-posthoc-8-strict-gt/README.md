# X — 与其他结构的磷脂位置重合 | 8SUR · 仅 GT 命中的脂质链候选 · 整图 GT

本页考察 8SUR 的仅 GT 命中的脂质链候选。LigandSeek 用早版去配体受体（GT）搜索整张图。检查登记配体以外的区域时，区域 8 与按邻近蛋白配准的 9O1I 的 A 链 1006 位 PGW 相邻。排除蛋白附近的体素后，原图两半之间的密度相关为 0.855。蓝色是参照坐标，绿色是这一条件的正式区域。另一样品的脂质链经过此处，GT 区域与它相容。该样品不能证明当前图中的脂质化学身份。 仅 GT 自动前景与外部脂质重合。

8SUR, unpaired lipid-chain region. STRICT-GT. Post-hoc region 8 overlaps protein-registered comparison coordinates from 9O1I chain A residue 1006 (PGW). The half-map correlation outside the protein is 0.855. This tests spatial recurrence and does not chemically identify every feature.

## 重建科学图版

在本目录运行以下命令。`重建输出/view.png` 是本页的原生图，`view.cxs` 是可编辑的会话。

```powershell
python -B "../findings-x-5wj9-a179-strict-ca2/native_tools/rebuild.py" . "重建输出"
```

[科学记录与原件](<trace.md>) · [生产声明](<scene.json>) · [原生会话](<../../../../Chimera/BACKUP/X/8SUR/findings-x-8sur-posthoc-8-strict-gt/view.cxs>) · [出版图像](<../../../../Chimera/BACKUP/X/8SUR/findings-x-8sur-posthoc-8-strict-gt/view.png>)

## 生成候选 PPT

从论文根目录执行下列命令，可依据该页的原生视图、图注和批注得到独立页。[本册目录与发布命令](../README.md)

```powershell
D:/Anaconda/python.exe -X utf8 -B TOOLS/figure_runner/run.py --figure findings-x-8sur-posthoc-8-strict-gt
```
