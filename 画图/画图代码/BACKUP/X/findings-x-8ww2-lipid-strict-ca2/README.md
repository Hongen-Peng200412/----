# X — 同一区域覆盖相邻脂质 | 8WW2 · GPR3 脂质口袋 · 整图 CA2

本页考察 8WW2 的GPR3 脂质口袋。LigandSeek 用 CryoAtom2 受体（CA2）搜索整张图。整图区域 0 同时覆盖沉积油酸和棕榈酸两份相邻脂质。与油酸的预测侧/参照侧覆盖为 50.5% / 91.3%，与棕榈酸为 34.5% / 72.0%。该区域低于默认阈值，由第一个预算位置进入姿态预测。Match 对油酰乙醇胺的评分稍高。模型将两段脂质合并，首选姿态不能判定头基身份。

8WW2, GPR3 lipid pocket. STRICT-CA2. Find locates the lipid pocket; the two independently prepared samples distinguish tail density from head-group chemistry. The actual poses do not establish chemical identity.

## 重建科学图版

在本目录运行以下命令。`重建输出/view.png` 是本页的原生图，`view.cxs` 是可编辑的会话。

```powershell
python -B "../findings-x-5wj9-a179-strict-ca2/native_tools/rebuild.py" . "重建输出"
```

[科学记录与原件](<trace.md>) · [生产声明](<archived-scene.json>) · [原生会话](<../../../../Chimera/BACKUP/X/Native/8WW2/ca2-pose.cxs>) · [出版图像](<../../../../Chimera/BACKUP/X/Native/8WW2/ca2-pose.png>)

## 生成候选 PPT

从论文根目录执行下列命令，可依据该页的原生视图、图注和批注得到独立页。[本册目录与发布命令](../README.md)

```powershell
D:/Anaconda/python.exe -X utf8 -B TOOLS/figure_runner/run.py --figure findings-x-8ww2-lipid-strict-ca2
```
