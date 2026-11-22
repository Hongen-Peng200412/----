# Refine — 用早版已知受体与位点 — M｜7WDB · A907 · A1L8M

早版 7WDB v1.2 在这个位点建为 7OC A907，后来的 7WDB v2.0 建为 A1L8M A907。7OC 为早版二酰甘油，A1L8M 为修订版二酰甘油。本次使用早版人工受体。查询中心取自早版 7OC A907 的已建配体。Match 对 6 个候选实际评分，原始分数为 657 1.78125、7OC 8.375、A1L8M 8.5、POV 8.375、PTY 7.53125、Y01 4.53125，A1L8M 唯一排第一。中间两图以相同视角分别放大早版与后版的已建配体，蓝色配体来自后版坐标。本页的身份结论限于所列实际候选及其分数。

[page.json](page.json) 保存科学判定、四面板路径、位点框及原生文件。[trace.md](trace.md) 记录原始数据和排序。[ChimeraX](ChimeraX) 保存本页重建入口、真实输入提取件及其逐图重开收据。

## 正式复现命令

在本页生产目录的 PowerShell 中执行以下命令，ChimeraX 从存档坐标和原始预测提取件重新导出四个分镜的 PNG 和 CXS。

```powershell
& 'D:/ChimeraX 1.10.1/bin/ChimeraX-console.exe' --notools --silent --exit 'ChimeraX/rebuild.cxc'
```

## 重开核查

[原生会话复核记录](ChimeraX/reopening.json) 逐幅给出 CXS、图像 SHA-256、实际模型数及重开导出与原图的差异。完整初始会话的模型清单保存在 [7WDB 初始会话](../findings-match-7wdb-a-907-a1l8m-match-build-pair-gt-archive-top5/ChimeraX/initial-session.json)。

## 原生命令的归属

[rebuild.cxc](ChimeraX/rebuild.cxc) 依次读取以下命令。多个成果页使用同一原始坐标或同一幅面板时，命令只保存在其署名生产目录。

- 读入沉积结构由 [findings-match-7wdb-a-907-a1l8m-match-build-pair-gt-archive-top5](../findings-match-7wdb-a-907-a1l8m-match-build-pair-gt-archive-top5/ChimeraX/sources.cxc) 提供。
- 早版全景由 [findings-match-7wdb-a-907-a1l8m-match-build-pair-gt-archive-top5](../findings-match-7wdb-a-907-a1l8m-match-build-pair-gt-archive-top5/ChimeraX/earlier.cxc) 提供。
- 早版局部由 [findings-match-7wdb-a-907-a1l8m-match-build-pair-gt-archive-top5](../findings-match-7wdb-a-907-a1l8m-match-build-pair-gt-archive-top5/ChimeraX/upper.cxc) 提供。
- 预测与参照局部由 [findings-match-7wdb-a-907-a1l8m-match-only-pair-ca2-archive-match](../findings-match-7wdb-a-907-a1l8m-match-only-pair-ca2-archive-match/ChimeraX/lower.cxc) 提供。
- 参照全景由 [findings-match-7wdb-a-907-a1l8m-match-build-pair-gt-archive-top5](../findings-match-7wdb-a-907-a1l8m-match-build-pair-gt-archive-top5/ChimeraX/later.cxc) 提供。

## 生成候选 PPT

在论文根目录运行下列命令，可从本图声明的原生图像、图注与批注生成单页候选。完整图集依照[本册页序](../README.md)装订。

```powershell
D:/Anaconda/python.exe -X utf8 -B TOOLS/figure_runner/run.py --figure findings-match-7wdb-a-907-a1l8m-match-only-union-gt-archive-match
```
