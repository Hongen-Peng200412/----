# Refine — 用早版受体全图 — F+B｜9OTY · B502 · A1CEK

早版 9OTY v1.1 在这里建有 A1CEH B502。图中以9OTY v3.0 · 事后参照 的 A1CEK D1 为参照。本次使用早版人工受体。v3.0 是预测完成后另行检查的参照；该组姿态与按 v2.2 评估的原实验完全相同。先搜索整张电镜图。与该实例配对的区域编号为 1，考察顺位第 2，区域与配体的双向覆盖分别为 59.4% 和 67.4%。后续步骤使用该预测区域的中心。Build 使用给定身份 A1CEH。下图绿色是模型原排名第 1 位的姿态。它与参照的重原子 RMSD 为 0.679 Å，早版为 1.408 Å，相对改善 0.728 Å。这一姿态低于 2 Å。首选也是原排名前五中 RMSD 最低的姿态。按原始三维坐标核查，C17 在该姿态中为 S，参照为 S。旧版 A1CEH 与 v3.0 的 A1CEK 在 C17 的构型相反。Match 使用去手性的候选表示，这一比较只能检验相同化学连接关系下的空间姿态。按全体沉积实例（3 份）折算，这个区域首次进入 100% 的检查预算。该区域通过了 Find 的默认前景阈值。这里用参考实例在已经冻结的 Find 输出中配对区域，再向 Build 提供配体身份；建模中心仍取自该预测区域。

[page.json](page.json) 保存科学判定、四面板路径、位点框及原生文件。[trace.md](trace.md) 记录原始数据和排序。[ChimeraX](ChimeraX) 保存本页重建入口、真实输入提取件及其逐图重开收据。

## 正式复现命令

在本页生产目录的 PowerShell 中执行以下命令，ChimeraX 从存档坐标和原始预测提取件重新导出四个分镜的 PNG 和 CXS。

```powershell
& 'D:/ChimeraX 1.10.1/bin/ChimeraX-console.exe' --notools --silent --exit 'ChimeraX/rebuild.cxc'
```

## 重开核查

[原生会话复核记录](ChimeraX/reopening.json) 逐幅给出 CXS、图像 SHA-256、实际模型数及重开导出与原图的差异。完整初始会话的模型清单保存在 [9OTY 初始会话](../findings-build-9oty-b-502-a1ceh-build-only-ca2-archive-top1/ChimeraX/initial-session.json)。

## 原生命令的归属

[rebuild.cxc](ChimeraX/rebuild.cxc) 依次读取以下命令。多个成果页使用同一原始坐标或同一幅面板时，命令只保存在其署名生产目录。

- 读入沉积结构由 [findings-build-9oty-b-502-a1ceh-build-only-ca2-v3-0-top1](../findings-build-9oty-b-502-a1ceh-build-only-ca2-v3-0-top1/ChimeraX/sources.cxc) 提供。
- 早版全景由 [findings-build-9oty-b-502-a1ceh-build-only-ca2-v3-0-top1](../findings-build-9oty-b-502-a1ceh-build-only-ca2-v3-0-top1/ChimeraX/earlier.cxc) 提供。
- 参照全景由 [findings-build-9oty-b-502-a1ceh-build-only-ca2-v3-0-top1](../findings-build-9oty-b-502-a1ceh-build-only-ca2-v3-0-top1/ChimeraX/later.cxc) 提供。
- 早版局部由 [findings-build-9oty-b-502-a1ceh-build-only-ca2-v3-0-top1](../findings-build-9oty-b-502-a1ceh-build-only-ca2-v3-0-top1/ChimeraX/upper.cxc) 提供。
- 预测与参照局部由 [findings-build-9oty-b-502-a1ceh-find-build-gt-v3-0-top1-top5](ChimeraX/lower.cxc) 提供。

## 生成候选 PPT

在论文根目录运行下列命令，可从本图声明的原生图像、图注与批注生成单页候选。完整图集依照[本册页序](../README.md)装订。

```powershell
D:/Anaconda/python.exe -X utf8 -B TOOLS/figure_runner/run.py --figure findings-build-9oty-b-502-a1ceh-find-build-gt-v3-0-top1-top5
```
