# X — ACP 姿态更接近同图重拟合 | 7BSP · A 链 1101 位 ACP · 旧中心 Build CA2 · 姿态 5

本页考察 7BSP 的A 链 1101 位 ACP。实验提供早版位点和身份，用 CryoAtom2 受体（CA2）生成姿态。7BSP 原沉积 ACP 与作者在同一张 EMD-30163 上重新对接的 ACP 相差 1.915 Å。图中是本次正式排名第 5 的实际姿态（样本 0），全分子 31 个重原子的固定坐标对称 RMSD 为 1.872 Å，改善 0.043 Å。这项小幅整体改善来自其余 27 个原子（RMSD 1.130 Å）。末端 γ 磷酸四个原子的 RMSD 从 3.642 Å 增至 4.307 Å，四个原子在推荐等值下均未得到密度支持。参照属于同图拟合，4 Å 地图仍允许多种解释。 在模型原排名前五中选取距同图参照最近的姿态，这一步用到了比较参照。

7BSP, A1101 ACP. BUILD-ONLY-CA2. Original ACP is 1.915 Å from the EMERALD same-map alternative. Model rank 5 reaches 1.872 Å, improving by 0.043 Å. The terminal phosphate contributes most of this change. The author model is not an independent experimental ground truth.

## 重建科学图版

在本目录运行以下命令。`重建输出/view.png` 是本页的原生图，`view.cxs` 是可编辑的会话。

```powershell
python -B "../findings-x-5wj9-a179-strict-ca2/native_tools/rebuild.py" . "重建输出"
```

[科学记录与原件](<trace.md>) · [生产声明](<archived-scene.json>) · [原生会话](<../../../../Chimera/BACKUP/X/Native/7BSP-oldcenter/ca2-fifth.cxs>) · [出版图像](<../../../../Chimera/BACKUP/X/Native/7BSP-oldcenter/ca2-fifth.png>)

## 生成候选 PPT

从论文根目录执行下列命令，可依据该页的原生视图、图注和批注得到独立页。[本册目录与发布命令](../README.md)

```powershell
D:/Anaconda/python.exe -X utf8 -B TOOLS/figure_runner/run.py --figure findings-x-7bsp-acp-pose5-build-only-ca2
```
