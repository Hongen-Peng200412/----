# X — 脂肪链位置与头基归属 | 8X2K · GPR3 脂质口袋 · 整图 CA2

本页考察 8X2K 的GPR3 脂质口袋。LigandSeek 用 CryoAtom2 受体（CA2）搜索整张图。整图区域与本图油酰乙醇胺的预测侧/参照侧覆盖为 81.3% / 84.4%。油酸得 7.6875，油酰乙醇胺得 7.59375。本样品羟乙基的三个原子均达到主图推荐等值 0.5，辅助区分两个头基。油酸尾链可与参考酰链重合，无法因此确认头基。

8X2K, GPR3 lipid pocket. STRICT-CA2. Find locates the lipid pocket; the two independently prepared samples distinguish tail density from head-group chemistry. The actual poses do not establish chemical identity.

## 重建科学图版

在本目录运行以下命令。`重建输出/view.png` 是本页的原生图，`view.cxs` 是可编辑的会话。

```powershell
python -B "../findings-x-5wj9-a179-strict-ca2/native_tools/rebuild.py" . "重建输出"
```

[科学记录与原件](<trace.md>) · [生产声明](<archived-scene.json>) · [原生会话](<../../../../Chimera/BACKUP/X/Native/8X2K/both-receptors/ca2-rank1.cxs>) · [出版图像](<../../../../Chimera/BACKUP/X/Native/8X2K/both-receptors/ca2-rank1.png>)

## 生成候选 PPT

从论文根目录执行下列命令，可依据该页的原生视图、图注和批注得到独立页。[本册目录与发布命令](../README.md)

```powershell
D:/Anaconda/python.exe -X utf8 -B TOOLS/figure_runner/run.py --figure findings-x-8x2k-lipid-strict-ca2
```
