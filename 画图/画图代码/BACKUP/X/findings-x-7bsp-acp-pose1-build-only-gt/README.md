# X — ACP 姿态更接近同图重拟合 | 7BSP · A 链 1101 位 ACP · 旧中心 Build GT · 姿态 1

本页考察 7BSP 的A 链 1101 位 ACP。实验提供早版位点和身份，用早版去配体受体（GT）生成姿态。7BSP 原沉积 ACP 与作者在同一张 EMD-30163 上重新对接的 ACP 相差 1.915 Å。图中是本次正式排名第 1 的实际姿态（样本 47），全分子 31 个重原子的固定坐标对称 RMSD 为 1.283 Å，改善 0.632 Å。变化主要位于末端 γ 磷酸。参照属于同图拟合，4 Å 地图仍允许多种解释。 该首选同时是原排名前五中距参照最近的一份，两个结果共用本页。

7BSP, A1101 ACP. BUILD-ONLY-GT. Original ACP is 1.915 Å from the EMERALD same-map alternative. Model rank 1 reaches 1.283 Å, improving by 0.632 Å. The terminal phosphate contributes most of this change. The author model is not an independent experimental ground truth.

## 重建科学图版

在本目录运行以下命令。`重建输出/view.png` 是本页的原生图，`view.cxs` 是可编辑的会话。

```powershell
python -B "../findings-x-5wj9-a179-strict-ca2/native_tools/rebuild.py" . "重建输出"
```

[科学记录与原件](<trace.md>) · [生产声明](<archived-scene.json>) · [原生会话](<../../../../Chimera/BACKUP/X/Native/7BSP-oldcenter/gt-first.cxs>) · [出版图像](<../../../../Chimera/BACKUP/X/Native/7BSP-oldcenter/gt-first.png>)

## 生成候选 PPT

从论文根目录执行下列命令，可依据该页的原生视图、图注和批注得到独立页。[本册目录与发布命令](../README.md)

```powershell
D:/Anaconda/python.exe -X utf8 -B TOOLS/figure_runner/run.py --figure findings-x-7bsp-acp-pose1-build-only-gt
```
