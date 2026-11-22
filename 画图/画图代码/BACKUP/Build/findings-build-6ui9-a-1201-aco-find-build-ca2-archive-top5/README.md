# De novo — 用CA2 — F+B｜6UI9 · A1201 · ACO

早版 6UI9 v1.2 在这里建有 ACO A1202。图中以6UI9 v2.1 的 ACO A1201 为参照。ACO 为乙酰辅酶 A。本次使用CryoAtom2 重建受体。先搜索整张电镜图。与该实例配对的区域编号为 0，考察顺位第 1，区域与配体的双向覆盖分别为 80.2% 和 68.1%。后续步骤使用该预测区域的中心。Build 使用给定身份 ACO。下图绿色是模型原排名第 2 位的姿态。它与参照的重原子 RMSD 为 1.280 Å，早版为 1.293 Å，相对改善 0.013 Å。这一姿态低于 2 Å。在原排名前五中按参照 RMSD 选出这份姿态，选择使用了参考坐标。橙色、蓝色和绿色分别标记整份乙酰辅酶 A 的对应坐标；图中延伸的长链和多磷酸部分属于该分子。按全体沉积实例（12 份）折算，这个区域首次进入 100% 的检查预算。该区域通过了 Find 的默认前景阈值。这里用参考实例在已经冻结的 Find 输出中配对区域，再向 Build 提供配体身份；建模中心仍取自该预测区域。

[page.json](page.json) 保存科学判定、四面板路径、位点框及原生文件。[trace.md](trace.md) 记录原始数据和排序。[ChimeraX](ChimeraX) 保存本页重建入口、真实输入提取件及其逐图重开收据。

## 正式复现命令

在本页生产目录的 PowerShell 中执行以下命令，ChimeraX 从存档坐标和原始预测提取件重新导出四个分镜的 PNG 和 CXS。

```powershell
& 'D:/ChimeraX 1.10.1/bin/ChimeraX-console.exe' --notools --silent --exit 'ChimeraX/rebuild.cxc'
```

## 重开核查

[原生会话复核记录](ChimeraX/reopening.json) 逐幅给出 CXS、图像 SHA-256、实际模型数及重开导出与原图的差异。完整初始会话的模型清单保存在 [6UI9 初始会话](../findings-build-6ui9-a-1201-aco-build-only-ca2-archive-top5/ChimeraX/initial-session.json)。

## 原生命令的归属

[rebuild.cxc](ChimeraX/rebuild.cxc) 依次读取以下命令。多个成果页使用同一原始坐标或同一幅面板时，命令只保存在其署名生产目录。

- 读入沉积结构由 [findings-build-6ui9-a-1201-aco-build-only-ca2-archive-top5](../findings-build-6ui9-a-1201-aco-build-only-ca2-archive-top5/ChimeraX/sources.cxc) 提供。
- 早版全景由 [findings-build-6ui9-a-1201-aco-build-only-ca2-archive-top5](../findings-build-6ui9-a-1201-aco-build-only-ca2-archive-top5/ChimeraX/earlier.cxc) 提供。
- 参照全景由 [findings-build-6ui9-a-1201-aco-build-only-ca2-archive-top5](../findings-build-6ui9-a-1201-aco-build-only-ca2-archive-top5/ChimeraX/later.cxc) 提供。
- 早版局部由 [findings-build-6ui9-a-1201-aco-build-only-ca2-archive-top5](../findings-build-6ui9-a-1201-aco-build-only-ca2-archive-top5/ChimeraX/upper.cxc) 提供。
- 预测与参照局部由 [findings-build-6ui9-a-1201-aco-find-build-ca2-archive-top5](ChimeraX/lower.cxc) 提供。

## 生成候选 PPT

在论文根目录运行下列命令，可从本图声明的原生图像、图注与批注生成单页候选。完整图集依照[本册页序](../README.md)装订。

```powershell
D:/Anaconda/python.exe -X utf8 -B TOOLS/figure_runner/run.py --figure findings-build-6ui9-a-1201-aco-find-build-ca2-archive-top5
```
