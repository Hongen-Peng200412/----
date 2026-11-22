# De novo — 用CA2 — F+B｜8YYX · E401 · 胆固醇

8YYX v1.0 的早期公开坐标在此处缺少胆固醇（CLR），8YYX v2.1 在 E 链 401 处列出这一份配体。早版编号同为 E401 的白三烯与该胆固醇相隔 12.51 Å（最近重原子）。LigandSeek 用由 CryoAtom2 从早版序列建出的受体搜索 EMD-39682 全图（2.84 Å）。与该实例配对的区域编号为 0，在全图排第 1，首次进入 100% 检查预算。区域中被参考实例覆盖的体素占 83.5%，参考实例中被区域覆盖的体素占 61.0%，两者均达到 30%。该区域低于 Find 默认前景阈值，在按排名扩查候选时找到。这项 Find + Build 实验用晚版实例对 Find 区域作事后配对，再给定 CLR 身份，从实际预测区域中心建模。中下图青绿色显示模型首选也是原排名前五中距参照最近的姿态。按完整配体的对称等价重原子在地图坐标系内比较，RMSD 为 2.085 Å，处于 2 至不足 3 Å 的区间。已核查的 8 个手性中心中，7 个与参照相反（C3, C8, C9, C10, C13, C14, C17）。选图只依据原始排名和 RMSD。

## 图面与材料

[页面声明](page.json)保存四幅图、两个全景定位框及中英文图注。[原生视图](native.json)给出完整受体、模拟密度、同一地图的两份沉积坐标、Find 区域和实际绘出的姿态。每页的早、晚全景分别标出同一物理位点，上下局部采用相同相机，早版为橙色，晚版为蓝色，预测为青绿色。

## 复现

恢复原件后，在 ChimeraX 命令行运行第二条命令。已导出的视图可直接从 [页面声明](page.json) 的 cxs 路径打开。

```powershell
python "C:/Users/15919/Desktop/论文草稿/画图/画图代码/BACKUP/Find/findings-find-8xxv-a-402-imn-strict-gt-pose1/restore_inputs.py" "C:/Users/15919/Desktop/论文草稿/画图/画图代码/BACKUP/Find/findings-find-8yyx-e-401-clr-find-build-ca2-pose1/native.json"
```

```chimerax
runscript "C:/Users/15919/Desktop/论文草稿/画图/画图代码/BACKUP/Find/findings-find-8xxv-a-402-imn-strict-gt-pose1/render_views.py" "C:/Users/15919/Desktop/论文草稿/画图/画图代码/BACKUP/Find/findings-find-8yyx-e-401-clr-find-build-ca2-pose1/native.json"
```

[同一册共用的视图生成程序](<../findings-find-8xxv-a-402-imn-strict-gt-pose1/render_views.py>) · [输入恢复程序](<../findings-find-8xxv-a-402-imn-strict-gt-pose1/restore_inputs.py>) · [服务器来源与选图依据](trace.md)

[逐条件科学判定](evidence.json) · [四画面会话追溯](原生会话/README.md)

## 生成候选 PPT

在论文根目录运行下列命令，可从本图声明的原生图像、图注与批注生成单页候选。完整图集依照[本册页序](../README.md)装订。

```powershell
D:/Anaconda/python.exe -X utf8 -B TOOLS/figure_runner/run.py --figure findings-find-8yyx-e-401-clr-find-build-ca2-pose1
```
