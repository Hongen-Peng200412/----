# Refine — 用早版已知受体与位点 — B｜7OCF · A1408 · GLU

早版 7OCF v1.3 在这里建有 GLU A1408。图中以3TKD · 独立晶体 的 GLU B264 为参照。GLU 为谷氨酸。本次使用早版人工受体。右侧为独立晶体结构。使用 58 对口袋受体 Cα 配准后，在固定地图坐标系内比较 9/10 个共有重原子。晶体和电镜实验的样品与构象条件可有差异。查询中心取自早版 GLU A1408 的已建配体。Build 使用给定身份 GLU。下图绿色是模型原排名第 1 位的姿态。它与参照的重原子 RMSD 为 1.405 Å，早版为 1.684 Å，相对改善 0.278 Å。这一姿态低于 2 Å。首选也是原排名前五中 RMSD 最低的姿态。按原始三维坐标核查，Cα 在该姿态中为 R，参照为 S。两套结构共同可见的重原子有 9 个，化学模板共有 10 个；早版与预测均用这组共同原子比较。

[page.json](page.json) 保存科学判定、四面板路径、位点框及原生文件。[trace.md](trace.md) 记录原始数据和排序。[ChimeraX](ChimeraX) 保存本页重建入口、真实输入提取件及其逐图重开收据。

## 正式复现命令

在本页生产目录的 PowerShell 中执行以下命令，ChimeraX 从存档坐标和原始预测提取件重新导出四个分镜的 PNG 和 CXS。

```powershell
& 'D:/ChimeraX 1.10.1/bin/ChimeraX-console.exe' --notools --silent --exit 'ChimeraX/rebuild.cxc'
```

## 重开核查

[原生会话复核记录](ChimeraX/reopening.json) 逐幅给出 CXS、图像 SHA-256、实际模型数及重开导出与原图的差异。完整初始会话的模型清单保存在 [7OCF 初始会话](../findings-build-7ocf-a-1408-glu-build-only-ca2-3tkd-top5/ChimeraX/initial-session.json)。

## 原生命令的归属

[rebuild.cxc](ChimeraX/rebuild.cxc) 依次读取以下命令。多个成果页使用同一原始坐标或同一幅面板时，命令只保存在其署名生产目录。

- 读入沉积结构由 [findings-build-7ocf-a-1408-glu-build-only-ca2-3tkd-top5](../findings-build-7ocf-a-1408-glu-build-only-ca2-3tkd-top5/ChimeraX/sources.cxc) 提供。
- 早版全景由 [findings-build-7ocf-a-1408-glu-build-only-ca2-3tkd-top5](../findings-build-7ocf-a-1408-glu-build-only-ca2-3tkd-top5/ChimeraX/earlier.cxc) 提供。
- 参照全景由 [findings-build-7ocf-a-1408-glu-build-only-ca2-3tkd-top5](../findings-build-7ocf-a-1408-glu-build-only-ca2-3tkd-top5/ChimeraX/later.cxc) 提供。
- 早版局部由 [findings-build-7ocf-a-1408-glu-build-only-ca2-3tkd-top5](../findings-build-7ocf-a-1408-glu-build-only-ca2-3tkd-top5/ChimeraX/upper.cxc) 提供。
- 预测与参照局部由 [findings-build-7ocf-a-1408-glu-build-only-gt-3tkd-top1-top5](ChimeraX/lower.cxc) 提供。

## 生成候选 PPT

在论文根目录运行下列命令，可从本图声明的原生图像、图注与批注生成单页候选。完整图集依照[本册页序](../README.md)装订。

```powershell
D:/Anaconda/python.exe -X utf8 -B TOOLS/figure_runner/run.py --figure findings-build-7ocf-a-1408-glu-build-only-gt-3tkd-top1-top5
```
