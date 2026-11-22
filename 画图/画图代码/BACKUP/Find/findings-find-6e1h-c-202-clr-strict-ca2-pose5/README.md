# De novo — 用CA2 — F+M+B｜6E1H · C202 · 胆固醇

6E1H v1.3 的早期公开坐标在此处缺少胆固醇（CLR），6RVD v1.2 在 C 链 202 处列出这一份配体。LigandSeek 用由 CryoAtom2 从早版序列建出的受体搜索 EMD-8955 全图（3.5 Å）。与该实例配对的区域编号为 1，在全图排第 2，首次进入 100% 检查预算。区域中被参考实例覆盖的体素占 77.0%，参考实例中被区域覆盖的体素占 75.6%，两者均达到 30%。该区域通过 Find 的默认前景阈值。Match 在此预测区域比较候选并选出 CLR，各候选得分（由高到低）为 CLR 5.625, PLM 4.125, NAG 1.5625。首选与后版的化学骨架一致。中下图青绿色显示原排名第 5 位、前五中距参照最近的姿态。按完整配体的对称等价重原子在地图坐标系内比较，RMSD 为 1.300 Å，低于 2 Å。前五中的这一项用了晚版坐标作回顾性挑选。选图只依据原始排名和 RMSD。6RVD 将此胆固醇与 Shh-N 共价相接。该实例在原评估中单列于常规游离配体姿态分母之外；本页的坐标比较仅涉及胆固醇片段，共价键形成未作评估。Build 的位点来自这次全图搜索的预测区域中心，进入 Build 的身份为实际匹配结果 CLR。在 8 个手性中心中，有 5 个与晚版参照相反（C3, C8, C9, C10, C14）。

## 图面与材料

[页面声明](page.json)保存四幅图、两个全景定位框及中英文图注。[原生视图](native.json)给出完整受体、模拟密度、同一地图的两份沉积坐标、Find 区域和实际绘出的姿态。每页的早、晚全景分别标出同一物理位点，上下局部采用相同相机，早版为橙色，晚版为蓝色，预测为青绿色。

## 复现

恢复原件后，在 ChimeraX 命令行运行第二条命令。已导出的视图可直接从 [页面声明](page.json) 的 cxs 路径打开。

```powershell
python "C:/Users/15919/Desktop/论文草稿/画图/画图代码/BACKUP/Find/findings-find-8xxv-a-402-imn-strict-gt-pose1/restore_inputs.py" "C:/Users/15919/Desktop/论文草稿/画图/画图代码/BACKUP/Find/findings-find-6e1h-c-202-clr-strict-ca2-pose5/native.json"
```

```chimerax
runscript "C:/Users/15919/Desktop/论文草稿/画图/画图代码/BACKUP/Find/findings-find-8xxv-a-402-imn-strict-gt-pose1/render_views.py" "C:/Users/15919/Desktop/论文草稿/画图/画图代码/BACKUP/Find/findings-find-6e1h-c-202-clr-strict-ca2-pose5/native.json"
```

[同一册共用的视图生成程序](<../findings-find-8xxv-a-402-imn-strict-gt-pose1/render_views.py>) · [输入恢复程序](<../findings-find-8xxv-a-402-imn-strict-gt-pose1/restore_inputs.py>) · [服务器来源与选图依据](trace.md)

[逐条件科学判定](evidence.json) · [四画面会话追溯](原生会话/README.md)

## 生成候选 PPT

在论文根目录运行下列命令，可从本图声明的原生图像、图注与批注生成单页候选。完整图集依照[本册页序](../README.md)装订。

```powershell
D:/Anaconda/python.exe -X utf8 -B TOOLS/figure_runner/run.py --figure findings-find-6e1h-c-202-clr-strict-ca2-pose5
```
