# Refine — 用早版受体全图 — F+M+B｜7LEP · A901 · ZK1

早版 7LEP v1.3 在这里建有 ZK1 A901。图中以5ZG2 · 独立晶体 的 ZK1 B901 为参照。ZK1 为MPQX。本次使用早版人工受体。右侧为独立晶体结构。使用 63 对口袋受体 Cα 配准后，在固定地图坐标系内比较 27/27 个共有重原子。晶体和电镜实验的样品与构象条件可有差异。先搜索整张电镜图。与该实例配对的区域编号为 5，考察顺位第 6，区域与配体的双向覆盖分别为 69.5% 和 88.3%。后续步骤使用该预测区域的中心。Match 对 7 个候选实际评分，原始分数为 C14 -7.65625、D10 -8.125、D12 -7.78125、OCT -9.25、POV -3.9375、XVD 3.46875、ZK1 4.875，ZK1 唯一排第一。下图绿色是模型原排名第 3 位的姿态。它与参照的重原子 RMSD 为 0.727 Å，早版为 1.318 Å，相对改善 0.592 Å。这一姿态低于 2 Å。在原排名前五中按参照 RMSD 选出这份姿态，选择使用了参考坐标。按全体沉积实例（42 份）折算，这个区域首次进入 100% 的检查预算。该区域通过了 Find 的默认前景阈值。

[page.json](page.json) 保存科学判定、四面板路径、位点框及原生文件。[trace.md](trace.md) 记录原始数据和排序。[ChimeraX](ChimeraX) 保存本页重建入口、真实输入提取件及其逐图重开收据。

## 正式复现命令

在本页生产目录的 PowerShell 中执行以下命令，ChimeraX 从存档坐标和原始预测提取件重新导出四个分镜的 PNG 和 CXS。

```powershell
& 'D:/ChimeraX 1.10.1/bin/ChimeraX-console.exe' --notools --silent --exit 'ChimeraX/rebuild.cxc'
```

## 重开核查

[原生会话复核记录](ChimeraX/reopening.json) 逐幅给出 CXS、图像 SHA-256、实际模型数及重开导出与原图的差异。完整初始会话的模型清单保存在 [7LEP 初始会话](../findings-build-7lep-a-901-zk1-build-only-ca2-5zg2-top1/ChimeraX/initial-session.json)。

## 原生命令的归属

[rebuild.cxc](ChimeraX/rebuild.cxc) 依次读取以下命令。多个成果页使用同一原始坐标或同一幅面板时，命令只保存在其署名生产目录。

- 读入沉积结构由 [findings-build-7lep-a-901-zk1-build-only-ca2-5zg2-top1](../findings-build-7lep-a-901-zk1-build-only-ca2-5zg2-top1/ChimeraX/sources.cxc) 提供。
- 早版全景由 [findings-build-7lep-a-901-zk1-build-only-ca2-5zg2-top1](../findings-build-7lep-a-901-zk1-build-only-ca2-5zg2-top1/ChimeraX/earlier.cxc) 提供。
- 参照全景由 [findings-build-7lep-a-901-zk1-build-only-ca2-5zg2-top1](../findings-build-7lep-a-901-zk1-build-only-ca2-5zg2-top1/ChimeraX/later.cxc) 提供。
- 早版局部由 [findings-build-7lep-a-901-zk1-build-only-ca2-5zg2-top1](../findings-build-7lep-a-901-zk1-build-only-ca2-5zg2-top1/ChimeraX/upper.cxc) 提供。
- 预测与参照局部由 [findings-build-7lep-a-901-zk1-strict-gt-5zg2-top5](ChimeraX/lower.cxc) 提供。

## 生成候选 PPT

在论文根目录运行下列命令，可从本图声明的原生图像、图注与批注生成单页候选。完整图集依照[本册页序](../README.md)装订。

```powershell
D:/Anaconda/python.exe -X utf8 -B TOOLS/figure_runner/run.py --figure findings-build-7lep-a-901-zk1-strict-gt-5zg2-top5
```
