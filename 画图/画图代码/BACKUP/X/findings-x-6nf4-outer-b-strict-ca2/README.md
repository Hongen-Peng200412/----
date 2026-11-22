# X — 界面边缘的脂质样信号 | 6NF4 · B 链二聚体界面边缘 · 整图 CA2

本页考察 6NF4 的B 链二聚体界面边缘。LigandSeek 用 CryoAtom2 受体（CA2）搜索整张图。低于默认阈值的候选区域 5 排第 6。它覆盖该侧 39 体素及 29 体素的两处实验密度连通成分，最高分候选为磷脂酰乙醇胺（PEE）。LipIDens 报告附近有弯折脂质样密度，但未公布可将第 3 号分支和其他分支唯一对应的坐标。该结果只表明候选区域与未建模密度有交叠。

6NF4, B peripheral interface. STRICT-CA2. Below-default region 5 covers two interfacial density components (39 and 29 voxels). Their correspondence to the exact published branch and their chemistry remain unresolved.

## 重建科学图版

在本目录运行以下命令。`重建输出/view.png` 是本页的原生图，`view.cxs` 是可编辑的会话。

```powershell
python -B "../findings-x-5wj9-a179-strict-ca2/native_tools/rebuild.py" . "重建输出"
```

[科学记录与原件](<trace.md>) · [生产声明](<scene.json>) · [原生会话](<../../../../Chimera/BACKUP/X/6NF4/findings-x-6nf4-outer-b-strict-ca2/view.cxs>) · [出版图像](<../../../../Chimera/BACKUP/X/6NF4/findings-x-6nf4-outer-b-strict-ca2/view.png>)

## 生成候选 PPT

从论文根目录执行下列命令，可依据该页的原生视图、图注和批注得到独立页。[本册目录与发布命令](../README.md)

```powershell
D:/Anaconda/python.exe -X utf8 -B TOOLS/figure_runner/run.py --figure findings-x-6nf4-outer-b-strict-ca2
```
