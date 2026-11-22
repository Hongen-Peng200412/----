# De novo — 用CA2 — F+M+B｜9E1T · B802 · UGA

早版 9E1T v1.1 在这个位点建为 UDP B802，后来的 9E1T v2.0 建为 UGA B802。UDP 为尿苷二磷酸，UGA 为尿苷二磷酸葡萄糖醛酸。本次使用CryoAtom2 重建受体。先搜索整张电镜图。与该实例配对的区域编号为 0，考察顺位第 1，区域与配体的双向覆盖分别为 65.3% 和 81.0%。后续步骤使用该预测区域的中心。Match 对 2 个候选实际评分，原始分数为 UDP 3.5625、UGA 4.21875，UGA 唯一排第一。下图绿色是模型原排名第 5 位的姿态。它与参照的重原子 RMSD 为 2.642 Å。这一姿态位于 2 至 3 Å 之间。在原排名前五中按参照 RMSD 选出这份姿态，选择使用了参考坐标。已核查的 9 个碳立体中心中，0 个与参照不同。按全体沉积实例（4 份）折算，这个区域首次进入 100% 的检查预算。该区域通过了 Find 的默认前景阈值。

[page.json](page.json) 保存科学判定、四面板路径、位点框及原生文件。[trace.md](trace.md) 记录原始数据和排序。[ChimeraX](ChimeraX) 保存本页重建入口、真实输入提取件及其逐图重开收据。

## 正式复现命令

在本页生产目录的 PowerShell 中执行以下命令，ChimeraX 从存档坐标和原始预测提取件重新导出四个分镜的 PNG 和 CXS。

```powershell
& 'D:/ChimeraX 1.10.1/bin/ChimeraX-console.exe' --notools --silent --exit 'ChimeraX/rebuild.cxc'
```

## 重开核查

[原生会话复核记录](ChimeraX/reopening.json) 逐幅给出 CXS、图像 SHA-256、实际模型数及重开导出与原图的差异。完整初始会话的模型清单保存在 [9E1T 初始会话](../findings-match-9e1t-a-802-uga-find-match-build-ca2-archive-top1/ChimeraX/initial-session.json)。

## 原生命令的归属

[rebuild.cxc](ChimeraX/rebuild.cxc) 依次读取以下命令。多个成果页使用同一原始坐标或同一幅面板时，命令只保存在其署名生产目录。

- 读入沉积结构由 [findings-match-9e1t-a-802-uga-find-match-build-ca2-archive-top1](../findings-match-9e1t-a-802-uga-find-match-build-ca2-archive-top1/ChimeraX/sources.cxc) 提供。
- 早版全景由 [findings-match-9e1t-b-802-uga-find-match-build-ca2-archive-top1](../findings-match-9e1t-b-802-uga-find-match-build-ca2-archive-top1/ChimeraX/earlier.cxc) 提供。
- 早版局部由 [findings-match-9e1t-b-802-uga-find-match-build-ca2-archive-top1](../findings-match-9e1t-b-802-uga-find-match-build-ca2-archive-top1/ChimeraX/upper.cxc) 提供。
- 预测与参照局部由 [findings-match-9e1t-b-802-uga-find-match-build-ca2-archive-top5](ChimeraX/lower.cxc) 提供。
- 参照全景由 [findings-match-9e1t-b-802-uga-find-match-build-ca2-archive-top1](../findings-match-9e1t-b-802-uga-find-match-build-ca2-archive-top1/ChimeraX/later.cxc) 提供。

## 生成候选 PPT

在论文根目录运行下列命令，可从本图声明的原生图像、图注与批注生成单页候选。完整图集依照[本册页序](../README.md)装订。

```powershell
D:/Anaconda/python.exe -X utf8 -B TOOLS/figure_runner/run.py --figure findings-match-9e1t-b-802-uga-find-match-build-ca2-archive-top5
```
