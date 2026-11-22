# De novo — 用CA2 — F+B｜7LRD · B2003 · X5M

早版 7LRD v1.2 在这里建有 X5M B2003。图中以7KWE · 独立晶体 的 X5M B1101 为参照。本次使用CryoAtom2 重建受体。右侧为独立晶体结构。使用 76 对口袋受体 Cα 配准后，在固定地图坐标系内比较 22/22 个共有重原子。晶体和电镜实验的样品与构象条件可有差异。先搜索整张电镜图。与该实例配对的区域编号为 4，考察顺位第 5，区域与配体的双向覆盖分别为 73.5% 和 81.3%。后续步骤使用该预测区域的中心。Build 使用给定身份 X5M。下图绿色是模型原排名第 5 位的姿态。它与参照的重原子 RMSD 为 1.215 Å，早版为 1.517 Å，相对改善 0.302 Å。这一姿态低于 2 Å。在原排名前五中按参照 RMSD 选出这份姿态，选择使用了参考坐标。按原始三维坐标核查，C21 在该姿态中为 R，参照为 R。按全体沉积实例（8 份）折算，这个区域首次进入 100% 的检查预算。该区域通过了 Find 的默认前景阈值。该次严格实验只有一个候选身份，程序将它交给 Build，在预测区域中心自动建模。定位和建模均已完成，才用参照实例核对区域与姿态。

[page.json](page.json) 保存科学判定、四面板路径、位点框及原生文件。[trace.md](trace.md) 记录原始数据和排序。[ChimeraX](ChimeraX) 保存本页重建入口、真实输入提取件及其逐图重开收据。

## 正式复现命令

在本页生产目录的 PowerShell 中执行以下命令，ChimeraX 从存档坐标和原始预测提取件重新导出四个分镜的 PNG 和 CXS。

```powershell
& 'D:/ChimeraX 1.10.1/bin/ChimeraX-console.exe' --notools --silent --exit 'ChimeraX/rebuild.cxc'
```

## 重开核查

[原生会话复核记录](ChimeraX/reopening.json) 逐幅给出 CXS、图像 SHA-256、实际模型数及重开导出与原图的差异。完整初始会话的模型清单保存在 [7LRD 初始会话](../findings-build-7lrd-b-2003-x5m-find-build-ca2-7kwe-top5/ChimeraX/initial-session.json)。

## 原生命令的归属

[rebuild.cxc](ChimeraX/rebuild.cxc) 依次读取以下命令。多个成果页使用同一原始坐标或同一幅面板时，命令只保存在其署名生产目录。

- 读入沉积结构由 [findings-build-7lrd-b-2003-x5m-find-build-ca2-7kwe-top5](../findings-build-7lrd-b-2003-x5m-find-build-ca2-7kwe-top5/ChimeraX/sources.cxc) 提供。
- 早版全景由 [findings-build-7lrd-b-2003-x5m-find-build-ca2-7kwe-top5](../findings-build-7lrd-b-2003-x5m-find-build-ca2-7kwe-top5/ChimeraX/earlier.cxc) 提供。
- 参照全景由 [findings-build-7lrd-b-2003-x5m-find-build-ca2-7kwe-top5](../findings-build-7lrd-b-2003-x5m-find-build-ca2-7kwe-top5/ChimeraX/later.cxc) 提供。
- 早版局部由 [findings-build-7lrd-b-2003-x5m-find-build-ca2-7kwe-top5](../findings-build-7lrd-b-2003-x5m-find-build-ca2-7kwe-top5/ChimeraX/upper.cxc) 提供。
- 预测与参照局部由 [findings-build-7lrd-b-2003-x5m-strict-ca2-7kwe-top5](ChimeraX/lower.cxc) 提供。

## 生成候选 PPT

在论文根目录运行下列命令，可从本图声明的原生图像、图注与批注生成单页候选。完整图集依照[本册页序](../README.md)装订。

```powershell
D:/Anaconda/python.exe -X utf8 -B TOOLS/figure_runner/run.py --figure findings-build-7lrd-b-2003-x5m-strict-ca2-7kwe-top5
```
