# X — 与独立核苷酸口袋重合 | 7X7Y · d 链核苷酸口袋 · 整图 CA2

本页考察 7X7Y 的d 链核苷酸口袋。LigandSeek 用 CryoAtom2 受体（CA2）搜索整张图。本位点来自运行后的对称位点检查。图中蓝色原子为独立结构 7X3J 的 ATP，以口袋周围 12 Å 的蛋白 Cα 配准至 7X7Y。绿色为全图第 11 位预测区域。交集占预测体素的 50.1%、占参照体素的 73.5%。两个样品的制备不同，16 个位置共用一张 7X7Y 重建；这些数据定位了核苷酸口袋，无法从该比较确定核苷酸种类。

7X7Y, chain d nucleotide pocket. STRICT-CA2. The region at map-wide rank 11 overlaps locally registered ATP from the separate ATP–AlFx reconstruction 7X3J. Prediction/reference coverage is 50.1%/73.5%. All 16 sites share a reconstruction. Nucleotide identity remains open.

## 重建科学图版

在本目录运行以下命令。`重建输出/view.png` 是本页的原生图，`view.cxs` 是可编辑的会话。

```powershell
python -B "../findings-x-5wj9-a179-strict-ca2/native_tools/rebuild.py" . "重建输出"
```

[科学记录与原件](<trace.md>) · [生产声明](<scene.json>) · [原生会话](<../../../../Chimera/BACKUP/X/7X7Y/findings-x-7x7y-lower-d-strict-ca2/view.cxs>) · [出版图像](<../../../../Chimera/BACKUP/X/7X7Y/findings-x-7x7y-lower-d-strict-ca2/view.png>)

## 生成候选 PPT

从论文根目录执行下列命令，可依据该页的原生视图、图注和批注得到独立页。[本册目录与发布命令](../README.md)

```powershell
D:/Anaconda/python.exe -X utf8 -B TOOLS/figure_runner/run.py --figure findings-x-7x7y-lower-d-strict-ca2
```
