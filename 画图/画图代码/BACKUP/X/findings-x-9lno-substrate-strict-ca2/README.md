# X — 未归属密度位于底物口袋 | 9LNO · 底物口袋 · 整图 CA2

本页考察 9LNO 的底物口袋。LigandSeek 用 CryoAtom2 受体（CA2）搜索整张图。区域 1 排在全图第 2。交集占 GT 掩膜的 82.4%、占 CA2 的 95.5%。其中 70 个共同体素距蛋白重原子至少 3 Å，23 个达到主图等值 0.438，两半图的相关系数为 0.52。配准同研究的底物结合结构 9LNM 后，该区域位于底物口袋。该位置与功能一致，但 Match 的胆固醇预测缺少独立化学证据。蓝色为独立 9LNM 中的底物（ABU），绿色只显示本页受体对应的预测区域。

9LNO, substrate pocket. STRICT-CA2. The shared region falls in the protein-registered substrate pocket from 9LNM. Twenty-three of 70 protein-excluded common voxels exceed the primary-map contour. Chemical identity in 9LNO remains unresolved.

## 重建科学图版

在本目录运行以下命令。`重建输出/view.png` 是本页的原生图，`view.cxs` 是可编辑的会话。

```powershell
python -B "../findings-x-5wj9-a179-strict-ca2/native_tools/rebuild.py" . "重建输出"
```

[科学记录与原件](<trace.md>) · [生产声明](<scene.json>) · [原生会话](<../../../../Chimera/BACKUP/X/9LNO/findings-x-9lno-substrate-strict-ca2/view.cxs>) · [出版图像](<../../../../Chimera/BACKUP/X/9LNO/findings-x-9lno-substrate-strict-ca2/view.png>)

## 生成候选 PPT

从论文根目录执行下列命令，可依据该页的原生视图、图注和批注得到独立页。[本册目录与发布命令](../README.md)

```powershell
D:/Anaconda/python.exe -X utf8 -B TOOLS/figure_runner/run.py --figure findings-x-9lno-substrate-strict-ca2
```
