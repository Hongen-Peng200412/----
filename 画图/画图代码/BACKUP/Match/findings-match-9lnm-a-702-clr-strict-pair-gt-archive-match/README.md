# Refine — 用早版受体全图 — F+M｜9LNM · A702 · CLR

早版 9LNM v1.0 在这个位点建为 Y01 A702，后来的 9LNM v2.0 建为 CLR A702。Y01 为胆固醇半琥珀酸酯，CLR 为胆固醇。本次使用早版人工受体。先搜索整张电镜图。与该实例配对的区域编号为 3，考察顺位第 4，区域与配体的双向覆盖分别为 99.3% 和 40.2%。后续步骤使用该预测区域的中心。Match 对 2 个候选实际评分，原始分数为 Y01 1.96094、CLR 2.73438，CLR 唯一排第一。下方蓝色是后版坐标，绿色体积是实际 Find 预测区域。本页的身份结论限于所列实际候选及其分数。该区域未越过 Find 的默认前景阈值，依原始区域排名纳入评估。按全体沉积实例（7 份）折算，这个区域首次进入 100% 的检查预算。

[page.json](page.json) 保存科学判定、四面板路径、位点框及原生文件。[trace.md](trace.md) 记录原始数据和排序。[ChimeraX](ChimeraX) 保存本页重建入口、真实输入提取件及其逐图重开收据。

## 正式复现命令

在本页生产目录的 PowerShell 中执行以下命令，ChimeraX 从存档坐标和原始预测提取件重新导出四个分镜的 PNG 和 CXS。

```powershell
& 'D:/ChimeraX 1.10.1/bin/ChimeraX-console.exe' --notools --silent --exit 'ChimeraX/rebuild.cxc'
```

## 重开核查

[原生会话复核记录](ChimeraX/reopening.json) 逐幅给出 CXS、图像 SHA-256、实际模型数及重开导出与原图的差异。完整初始会话的模型清单保存在 [9LNM 初始会话](../findings-match-9lnm-a-702-clr-match-build-union-gt-archive-top5/ChimeraX/initial-session.json)。

## 原生命令的归属

[rebuild.cxc](ChimeraX/rebuild.cxc) 依次读取以下命令。多个成果页使用同一原始坐标或同一幅面板时，命令只保存在其署名生产目录。

- 读入沉积结构由 [findings-match-9lnm-a-702-clr-match-build-union-gt-archive-top5](../findings-match-9lnm-a-702-clr-match-build-union-gt-archive-top5/ChimeraX/sources.cxc) 提供。
- 早版全景由 [findings-match-9lnm-a-702-clr-match-build-union-gt-archive-top5](../findings-match-9lnm-a-702-clr-match-build-union-gt-archive-top5/ChimeraX/earlier.cxc) 提供。
- 早版局部由 [findings-match-9lnm-a-702-clr-match-build-union-gt-archive-top5](../findings-match-9lnm-a-702-clr-match-build-union-gt-archive-top5/ChimeraX/upper.cxc) 提供。
- 预测与参照局部由 [findings-match-9lnm-a-702-clr-strict-pair-gt-archive-match](ChimeraX/lower.cxc) 提供。
- 参照全景由 [findings-match-9lnm-a-702-clr-match-build-union-gt-archive-top5](../findings-match-9lnm-a-702-clr-match-build-union-gt-archive-top5/ChimeraX/later.cxc) 提供。

## 生成候选 PPT

在论文根目录运行下列命令，可从本图声明的原生图像、图注与批注生成单页候选。完整图集依照[本册页序](../README.md)装订。

```powershell
D:/Anaconda/python.exe -X utf8 -B TOOLS/figure_runner/run.py --figure findings-match-9lnm-a-702-clr-strict-pair-gt-archive-match
```
