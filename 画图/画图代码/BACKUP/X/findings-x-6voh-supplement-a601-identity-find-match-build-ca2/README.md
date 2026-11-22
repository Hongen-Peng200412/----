# X — 同图 ADP 替代解释 | 6VOH · A 链 601 位核苷酸 · 整图 F+M+B CA2

本页考察 6VOH 的A 链 601 位核苷酸。实验以CryoAtom2 受体（CA2）从整图先找位置，再选身份和建模。完整运行从全图找回该位点并选出与 EMERALD-ID 同图解释一致的身份。首选姿态距作者参照 4.068 Å，原排名前五中最近也为 3.947 Å。空间定位和候选选择可讨论；姿态未达 3 Å 门槛。同批颗粒的聚焦重建 6VOI 沉积 ATP，这个结果允许部分占有和不同磷酸状态。

6VOH, A601 nucleotide. FIND-MATCH-BUILD-CA2. The full run selects the published alternative but its ranked poses do not reach the 3 Å cutoff.

## 重建科学图版

在本目录运行以下命令。`重建输出/view.png` 是本页的原生图，`view.cxs` 是可编辑的会话。

```powershell
python -B "../findings-x-5wj9-a179-strict-ca2/native_tools/rebuild.py" . "重建输出"
```

[科学记录与原件](<trace.md>) · [生产声明](<scene.json>) · [原生会话](<../../../../Chimera/BACKUP/X/6VOH/findings-x-6voh-supplement-a601-identity-find-match-build-ca2/view.cxs>) · [出版图像](<../../../../Chimera/BACKUP/X/6VOH/findings-x-6voh-supplement-a601-identity-find-match-build-ca2/view.png>)

## 生成候选 PPT

从论文根目录执行下列命令，可依据该页的原生视图、图注和批注得到独立页。[本册目录与发布命令](../README.md)

```powershell
D:/Anaconda/python.exe -X utf8 -B TOOLS/figure_runner/run.py --figure findings-x-6voh-supplement-a601-identity-find-match-build-ca2
```
