# X — 糖基化位点有独立支持 | 8SUR · B 链 Asn785 的起始糖 · 整图 CA2

本页考察 8SUR 的B 链 Asn785 的起始糖。LigandSeek 用 CryoAtom2 受体（CA2）搜索整张图。检查登记配体以外的区域时，区域 5 与按邻近蛋白配准的 8SUR 的 A 链 1004 位 NAG 相邻。排除蛋白附近的体素后，原图两半之间的密度相关为 0.796。蓝色是参照坐标，绿色是这一条件的正式区域。Asn 侧链和 N-糖基化序列一起支持连接起始糖，无法决定整条糖链。 这里的蓝色 NAG 来自同一 8SUR 的 A 链，B 链 Asn785 的修饰另有组织糖蛋白组学支持。

8SUR, B785 N-glycan. STRICT-CA2. Post-hoc region 5 overlaps protein-registered comparison coordinates from 8SUR chain A residue 1004 (NAG). The half-map correlation outside the protein is 0.796. This tests spatial recurrence and does not chemically identify every feature.

## 重建科学图版

在本目录运行以下命令。`重建输出/view.png` 是本页的原生图，`view.cxs` 是可编辑的会话。

```powershell
python -B "../findings-x-5wj9-a179-strict-ca2/native_tools/rebuild.py" . "重建输出"
```

[科学记录与原件](<trace.md>) · [生产声明](<scene.json>) · [原生会话](<../../../../Chimera/BACKUP/X/8SUR/findings-x-8sur-posthoc-7-strict-ca2/view.cxs>) · [出版图像](<../../../../Chimera/BACKUP/X/8SUR/findings-x-8sur-posthoc-7-strict-ca2/view.png>)

## 生成候选 PPT

从论文根目录执行下列命令，可依据该页的原生视图、图注和批注得到独立页。[本册目录与发布命令](../README.md)

```powershell
D:/Anaconda/python.exe -X utf8 -B TOOLS/figure_runner/run.py --figure findings-x-8sur-posthoc-7-strict-ca2
```
