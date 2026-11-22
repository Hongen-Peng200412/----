# X — 定位胞质核苷酸口袋 | 6NPL · B 链胞质核苷酸口袋 · 整图 CA2

本页考察 6NPL 的B 链胞质核苷酸口袋。LigandSeek 用 CryoAtom2 受体（CA2）搜索整张图。斑马鱼 NKCC1 胞质口袋的预测与 ADP 参照重合，交集占预测的 65.4%、占参照的 91.7%。B 链参照为作者在同图的 ADP 假设，A 链参照由二聚体对应关系转移。独立人源 NKCC1 结构 9C0E 的 ATP 经局部配准也落入相应口袋。两个拷贝位于同一张图，现有证据无法确定 6NPL 中是 ATP、ADP 还是部分占有。

6NPL, B cytosolic nucleotide pocket. STRICT-CA2. Coverage of prediction and ADP reference is 65.4% and 91.7%. Human NKCC1 9C0E independently supports the nucleotide pocket; phosphorylation state and occupancy in 6NPL remain open.

## 重建科学图版

在本目录运行以下命令。`重建输出/view.png` 是本页的原生图，`view.cxs` 是可编辑的会话。

```powershell
python -B "../findings-x-5wj9-a179-strict-ca2/native_tools/rebuild.py" . "重建输出"
```

[科学记录与原件](<trace.md>) · [生产声明](<archived-scene.json>) · [原生会话](<../../../../Chimera/BACKUP/X/Native/6NPL/B-ca2.cxs>) · [出版图像](<../../../../Chimera/BACKUP/X/Native/6NPL/B-ca2.png>)

## 生成候选 PPT

从论文根目录执行下列命令，可依据该页的原生视图、图注和批注得到独立页。[本册目录与发布命令](../README.md)

```powershell
D:/Anaconda/python.exe -X utf8 -B TOOLS/figure_runner/run.py --figure findings-x-6npl-nkcc-b-strict-ca2
```
