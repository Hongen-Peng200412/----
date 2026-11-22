# 6VOH A601 严格全图 Find 区域与两种已发表原子模型

同一张 EMD-21264 实验图上，去配体沉积受体（GT，琥珀色半透明表面）和 CryoAtom2 受体（CA2，绿色网格）各自独立得到的 A601 区域编号均为 4，均列全图五个区域中的第 5。蓝色为 6VOH 沉积 ATP，紫色为 EMERALD-ID 同图作者 ADP，球形标记分别为 ATP 的 γ 磷和 ADP 的末端 β 磷。灰网格来自 4.16 Å 原始密度图，按作者推荐等值 0.013 显示，并限定在任一配体重原子 2.8 Å 内。[查看 PNG](C:/Users/15919/Desktop/论文草稿/画图/Chimera/BACKUP/6VOH/strict-comparison/A601-strict.png) · [编辑终态](C:/Users/15919/Desktop/论文草稿/画图/Chimera/BACKUP/6VOH/strict-comparison/A601-strict.cxs) · [初态材料与命令](C:/Users/15919/Desktop/论文草稿/画图/Chimera/BACKUP/6VOH/strict-comparison/initial.md)

GT、CA2 导出的 Find 概率阈值分别为 0.4313049、0.5276184。图中读取冻结二值区域里的全部体素，保留原索引和物理坐标，以二值场等值 0.5 画边界。GT 有 342 个体素，CA2 有 290 个，共享 271 个，并集 361 个。最终截图的两层表示均保留完整区域。相机与同病例已发布 A601 沉积 ATP 面板复用同一朝向和中心。[完整区域、原始阈值和相机](C:/Users/15919/Desktop/论文草稿/画图/画图代码/BACKUP/6VOH/strict-comparison/strict_native_view.json)

|严格输入|对沉积 ATP 的双向覆盖（区域 / 参考）|对同图作者 ADP 的双向覆盖（区域 / 参考）|ADP−ATP 原始分差|
|---|---:|---:|---:|
|GT|74.9% / 79.0%|67.5% / 86.2%|+0.9414|
|CA2|68.3% / 61.1%|60.7% / 65.7%|+0.6016|

两种受体均在这里首选 ADP，且同一区域对两种原子模型的双向覆盖都达到 30%。同图作者只为 A601 提供替代坐标，两次严格运行的 Build 预算均为零。图中展示的原子均有外部来源，现有密度仍允许两种解释。[四条件匹配和原始分数](C:/Users/15919/Desktop/论文草稿/画图/画图代码/BACKUP/6VOH/strict-comparison/strict_comparison.md) · [原沉积](https://www.rcsb.org/structure/6VOH) · [EMERALD-ID 图 3](https://doi.org/10.1016/j.str.2025.07.002)

## 从初态一次粘贴恢复终态

在一个空的 ChimeraX 窗口打开 [initial.cxs](C:/Users/15919/Desktop/论文草稿/画图/Chimera/BACKUP/6VOH/strict-comparison/initial.cxs)。粘贴整行命令可复现颜色、相机、密度和身份标注。最后两个 save 命令把副本导出至本机临时工作目录，按需调整这两个目标位置。

```chimerax
windowsize 960 720; wait 2; set bgColor white; camera ortho; lighting soft; lighting depthCue false; hide #1-5 models; hide atoms; hide cartoons; hide pseudobonds; show #1-5 models; show #1/A:601 atoms; style #1/A:601 stick; size #1/A:601 stickRadius 0.19; color #1/A:601 #245887; style #1/A:601@PG sphere; size #1/A:601@PG atomRadius 0.34; show #2 atoms; style #2 stick; size #2 stickRadius 0.19; color #2 #873e78; style #2@PB sphere; size #2@PB atomRadius 0.34; volume #3 step 1 level 0.013 style mesh color #859197 meshLighting false; volume zone #3 nearAtoms #1/A:601|#2 range 2.8 newMap false; transparency #3 38 target s; volume #4 step 1 level 0.5 style surface color #dea557 surfaceSmoothing false; transparency #4 82 target s; volume #5 step 1 level 0.5 style mesh color #046f62 meshLighting false surfaceSmoothing false; transparency #5 0 target s; view #1/A:601; view matrix camera -0.02111479,-0.10355770,0.99439930,329.30809483,-0.76337947,-0.64060566,-0.08292267,143.55760442,0.64560510,-0.76085491,-0.06552757,179.00904241; zoom pixelSize 0.027; clip off; 2dlabels text "6VOH  |  A601 nucleotide site" xpos 0.038 ypos 0.925 size 24 color #24343d; 2dlabels text "Deposited ATP" xpos 0.038 ypos 0.864 size 16 color #245887; 2dlabels text "EMERALD-ID ADP" xpos 0.038 ypos 0.828 size 16 color #873e78; 2dlabels text "GT Find    blob 4    rank 5/5" xpos 0.038 ypos 0.128 size 16 color #996020; 2dlabels text "CA2 Find  blob 4    rank 5/5" xpos 0.038 ypos 0.090 size 16 color #1d7063; 2dlabels text "EMD-21264   0.013" xpos 0.038 ypos 0.052 size 16 color #647078; wait 2; save "C:/Users/15919/AppData/Local/Temp/ligandseek-evidence-inputs/match-alternative-6voh/strict-A601-native-v2/A601-strict.cxs" includeMaps true; save "C:/Users/15919/AppData/Local/Temp/ligandseek-evidence-inputs/match-alternative-6voh/strict-A601-native-v2/A601-strict.png" width 1200 height 900 supersample 1
```

模型 #1、#2 是两份配体，#3 是原始实验密度，#4、#5 分别是 GT、CA2 的 Find 区域。可在 Model Panel 中逐个开关，从同一视角检查互相覆盖的部分。
