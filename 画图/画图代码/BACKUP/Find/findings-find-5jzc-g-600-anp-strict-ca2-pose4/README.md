# De novo — 用CA2 — F+B｜5JZC · G600 · ATP 类似物 ANP

5JZC v1.2 的早期公开坐标在此处缺少ATP 类似物 ANP（ANP），5NP7 v1.5 在 G 链 600 处列出这一份配体。LigandSeek 用由 CryoAtom2 从早版序列建出的受体搜索 EMD-8183 全图（4.2 Å）。与该实例配对的区域编号为 9，在全图排第 10，首次进入 200% 检查预算。区域中被参考实例覆盖的体素占 62.4%，参考实例中被区域覆盖的体素占 81.9%，两者均达到 30%。该区域通过 Find 的默认前景阈值。匹配集合只包含 ANP，身份由这个单候选集合限定。中下图青绿色显示原排名第 4 位、前五中距参照最近的姿态。按完整配体的对称等价重原子在地图坐标系内比较，RMSD 为 1.607 Å，低于 2 Å。前五中的这一项用了晚版坐标作回顾性挑选。选图只依据原始排名和 RMSD。Build 的位点来自这次全图搜索的预测区域中心，进入 Build 的身份为实际匹配结果 ANP。在 4 个核糖碳手性中心中，有 1 个与晚版参照相反（C3'）。核糖构型的比较单列糖环的碳中心；磷酸端氧交换引起的 CIP 标记变化另见逐原子记录。

## 图面与材料

[页面声明](page.json)保存四幅图、两个全景定位框及中英文图注。[原生视图](native.json)给出完整受体、模拟密度、同一地图的两份沉积坐标、Find 区域和实际绘出的姿态。每页的早、晚全景分别标出同一物理位点，上下局部采用相同相机，早版为橙色，晚版为蓝色，预测为青绿色。

## 复现

恢复原件后，在 ChimeraX 命令行运行第二条命令。已导出的视图可直接从 [页面声明](page.json) 的 cxs 路径打开。

```powershell
python "C:/Users/15919/Desktop/论文草稿/画图/画图代码/BACKUP/Find/findings-find-8xxv-a-402-imn-strict-gt-pose1/restore_inputs.py" "C:/Users/15919/Desktop/论文草稿/画图/画图代码/BACKUP/Find/findings-find-5jzc-g-600-anp-strict-ca2-pose4/native.json"
```

```chimerax
runscript "C:/Users/15919/Desktop/论文草稿/画图/画图代码/BACKUP/Find/findings-find-8xxv-a-402-imn-strict-gt-pose1/render_views.py" "C:/Users/15919/Desktop/论文草稿/画图/画图代码/BACKUP/Find/findings-find-5jzc-g-600-anp-strict-ca2-pose4/native.json"
```

[同一册共用的视图生成程序](<../findings-find-8xxv-a-402-imn-strict-gt-pose1/render_views.py>) · [输入恢复程序](<../findings-find-8xxv-a-402-imn-strict-gt-pose1/restore_inputs.py>) · [服务器来源与选图依据](trace.md)

[逐条件科学判定](evidence.json) · [四画面会话追溯](原生会话/README.md)

## 生成候选 PPT

在论文根目录运行下列命令，可从本图声明的原生图像、图注与批注生成单页候选。完整图集依照[本册页序](../README.md)装订。

```powershell
D:/Anaconda/python.exe -X utf8 -B TOOLS/figure_runner/run.py --figure findings-find-5jzc-g-600-anp-strict-ca2-pose4
```
