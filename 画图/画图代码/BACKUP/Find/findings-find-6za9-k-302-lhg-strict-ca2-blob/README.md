# De novo — 用CA2 — F｜6ZA9 · K302 · 磷脂 LHG

6ZA9 v1.1 的早期公开坐标在此处缺少磷脂 LHG（LHG），6ZA9 v2.1 在 K 链 302 处列出这一份配体。LigandSeek 用由 CryoAtom2 从早版序列建出的受体搜索 EMD-11127 全图（3.76 Å）。与该实例配对的区域编号为 3，在全图排第 4，首次进入 100% 检查预算。区域中被参考实例覆盖的体素占 64.8%，参考实例中被区域覆盖的体素占 39.6%，两者均达到 30%。该区域低于 Find 默认前景阈值，在按排名扩查候选时找到。Match 在此预测区域比较候选并选出 S12，各候选得分（由高到低）为 S12 5.03125, LHG 4.53125, CDL 3.125。参照为 LHG。中下图青绿色表面为这一预测区域的完整体素掩码，蓝色为后版沉积配体。该页展示模型找回的位置。

## 图面与材料

[页面声明](page.json)保存四幅图、两个全景定位框及中英文图注。[原生视图](native.json)给出完整受体、模拟密度、同一地图的两份沉积坐标、Find 区域和实际绘出的姿态。每页的早、晚全景分别标出同一物理位点，上下局部采用相同相机，早版为橙色，晚版为蓝色，预测为青绿色。

## 复现

恢复原件后，在 ChimeraX 命令行运行第二条命令。已导出的视图可直接从 [页面声明](page.json) 的 cxs 路径打开。

```powershell
python "C:/Users/15919/Desktop/论文草稿/画图/画图代码/BACKUP/Find/findings-find-8xxv-a-402-imn-strict-gt-pose1/restore_inputs.py" "C:/Users/15919/Desktop/论文草稿/画图/画图代码/BACKUP/Find/findings-find-6za9-k-302-lhg-strict-ca2-blob/native.json"
```

```chimerax
runscript "C:/Users/15919/Desktop/论文草稿/画图/画图代码/BACKUP/Find/findings-find-8xxv-a-402-imn-strict-gt-pose1/render_views.py" "C:/Users/15919/Desktop/论文草稿/画图/画图代码/BACKUP/Find/findings-find-6za9-k-302-lhg-strict-ca2-blob/native.json"
```

[同一册共用的视图生成程序](<../findings-find-8xxv-a-402-imn-strict-gt-pose1/render_views.py>) · [输入恢复程序](<../findings-find-8xxv-a-402-imn-strict-gt-pose1/restore_inputs.py>) · [服务器来源与选图依据](trace.md)

[逐条件科学判定](evidence.json) · [四画面会话追溯](原生会话/README.md)

## 生成候选 PPT

在论文根目录运行下列命令，可从本图声明的原生图像、图注与批注生成单页候选。完整图集依照[本册页序](../README.md)装订。

```powershell
D:/Anaconda/python.exe -X utf8 -B TOOLS/figure_runner/run.py --figure findings-find-6za9-k-302-lhg-strict-ca2-blob
```
