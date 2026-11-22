# X — 预测姿态与同图替代身份相容 | 8DAR · A 链 901 位 ADP · 旧中心 M+B GT · 姿态 4

本页考察 8DAR 的A 链 901 位 ADP。实验在早版配体中心以早版去配体受体（GT）从候选中选身份，并以实际所选身份建模。沉积模型与 EMERALD-ID 针对同图的解释在配体身份上有分歧。Match 实际选中的分子交给 Build。图中橙色为 原排名第 4，为原排名前五中最近的一份的实际姿态（样本 34），蓝色为作者替代坐标。全部重原子按对称等价关系在本图固定坐标系比较，RMSD 为 0.808 Å，小于 2 Å。原排名前五的评价使用了参照坐标。同图的另一组 902 口袋在原沉积中是 ADP，提供内部对照。901 与 902 不能混为一次独立验证。

8DAR, A901 ADP. MATCH-BUILD-UNION-GT. The actual selected identity was passed to Build. Orange is model rank 4, sample 34; blue is the same-map author alternative. Symmetry-aware full-heavy-atom RMSD in the original map frame is 0.808 Å.

## 重建科学图版

在本目录运行以下命令。`重建输出/view.png` 是本页的原生图，`view.cxs` 是可编辑的会话。

```powershell
python -B "../findings-x-5wj9-a179-strict-ca2/native_tools/rebuild.py" . "重建输出"
```

[科学记录与原件](<trace.md>) · [生产声明](<scene.json>) · [原生会话](<../../../../Chimera/BACKUP/X/8DAR/findings-x-8dar-supplement-a901-pose4-match-build-union-gt/view.cxs>) · [出版图像](<../../../../Chimera/BACKUP/X/8DAR/findings-x-8dar-supplement-a901-pose4-match-build-union-gt/view.png>)

## 生成候选 PPT

从论文根目录执行下列命令，可依据该页的原生视图、图注和批注得到独立页。[本册目录与发布命令](../README.md)

```powershell
D:/Anaconda/python.exe -X utf8 -B TOOLS/figure_runner/run.py --figure findings-x-8dar-supplement-a901-pose4-match-build-union-gt
```
