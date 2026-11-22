# Findings 图册交付记录

49 个已运行病例共有 168 个基线条件和 30 个补充条件。四份 Findings 图集收录 419 张科学页。页数按物理拷贝、实际受体、任务、参照及达标姿态分别计数，同一病例可在不同证据类别出现。三张受控测试集 E2E 备用页独立成册。

| 正式 PowerPoint | 页数 | 可检验的结论 |
|---|---:|---|
| [受控测试集 E2E](../../画图/PPT/BACKUP-E2E/BACKUP-E2E-testset.pptx) | 3 | 原册开头三个受控例子，逐页保持原科学画面 |
| [Find 漏建](../../画图/PPT/BACKUP-Findings/BACKUP-Find.pptx) | 107 | 23 页定位，9 页定位和匹配，48 页给定身份后定位建模，27 页完整三阶段 |
| [Match 身份修订](../../画图/PPT/BACKUP-Findings/BACKUP-Match.pptx) | 18 | 5 页旧中心匹配，5 页全图定位后匹配，4 页旧中心匹配后建模，4 页完整三阶段 |
| [Build 姿态修订](../../画图/PPT/BACKUP-Findings/BACKUP-Build.pptx) | 100 | 46 页已知位置和身份的建模，38 页从预测区域给定身份建模，16 页完整三阶段；其中 30 页比较独立晶体结构 |
| [X 争议位点](../../画图/PPT/BACKUP-Findings/BACKUP-X.pptx) | 194 | 19 个病例。分别说明数据能支持的位置、候选解释、参照来源和替代解释 |

[逐病例、逐条件页码与未收录原因](Findings/49例覆盖.md) · [逐条件数据及图名](Findings/49例逐条件.json) · [原 111 页对应的新版病例页](Findings/原111页的去向.json)。旧 26 页 PDF 属于实验工作树中的历史展示稿。本次以可直接阅读备注和批注的正式 PPT 交付。

## 科学条件和读图方式

Find 比较预测区域与参考实例的两个体素覆盖率，两者均须达到 30%。页面记录区域的原编号、全图排名、默认阈值与检查预算。Find 成果可独立成立。Match 按本次实验实际提供的候选集合、实际模型及得分解释。已知单一身份进入 Build 的条件在图注中写明。同骨架立体异构体的身份判别受模型表征限制。

早版缺少同身份姿态时，Build 页以未舍入的完整对称等价重原子 RMSD < 3 Å 收录。早版已有同身份姿态时，计算早版和预测相对同一参照的 RMSD，逐页要求改善量大于零。全图预测使用实际预测区域中心，早版已知位点条件沿用早版配体中心。参照坐标用于评估、评估时的区域配对及前五选图。首选与前五中距参照最近的姿态相同则只占一页，分别达标的不同姿态各占一页。备注说明是否小于 2 Å 及已核实的立体构型。所有配体姿态按原排名与距离取用。7OCE 有五张独立晶体参照页的 RMSD 超过 3 Å，仍在同一位点比早版更接近晶体；这五页的 B 表示相对早版的坐标改善。

例如打开 [6FFC B702 首选页](../../画图/画图代码/BACKUP/Find/findings-find-6ffc-b-702-clr-strict-gt-pose1/README.md) 可以看到，早版漏建的胆固醇在全图第 5 位预测区域被找到。早版受体条件下，Match 从三种候选中选中胆固醇，首选姿态与 6HIJ 的重原子 RMSD 为 0.810 Å，八个手性中心均相符。8YYX 的严格任务找回位置后将其判为白三烯 E4，给定胆固醇后建模另有独立页。8YYX 的近似姿态及其手性偏差分别写入备注。

每页批注带有稳定图名、生产子目录以及服务器原件路径。Find、Match、Build 采用同一放大视角的上下对照，两张局部图贴合。下图显示后期参照和至多一份实际空间预测；纯身份匹配页以沉积坐标对照身份。X 页使用与自身证据相符的视图。独立晶体和同图计算假说分别标明。四组生产子目录的 README 含按正式页序排列的图名、原料、重建命令及备注。

## 正式合册命令

在论文仓库根目录分别执行。一条命令只生成所指类别的正式 PowerPoint。受控 E2E 的三页沿用原作者文件，迁位和实际 PowerPoint 像素验收记录见[三页原画面](Findings/验收/E2E-native.json)和[三页重建](Findings/验收/E2E-rebuilt.json)。

```powershell
D:/Anaconda/python.exe -X utf8 -B TOOLS/ppt/casebook.py --order 画图/画图代码/BACKUP/Find/页序.json
D:/Anaconda/python.exe -X utf8 -B TOOLS/ppt/casebook.py --order 画图/画图代码/BACKUP/Match/页序.json
D:/Anaconda/python.exe -X utf8 -B TOOLS/ppt/casebook.py --order 画图/画图代码/BACKUP/Build/页序.json
D:/Anaconda/python.exe -X utf8 -B TOOLS/ppt/casebook.py --order 画图/画图代码/BACKUP/X/页序.json
```

## 来源、科学复核与验收

科学输入为 [843 件已核对摘要的服务器原件](Findings/实验原件摘要.json)。源说明按病例收在[历史配体来源](../../追溯文档/source/Findings/README.md)。生产材料和脚本存入本页目录，作者可调整的会话与导图存入 [分类会话目录](../../画图/Chimera/BACKUP)。按 E2E、Find、Match、Build 和 X 顺序，会话数分别为 3、195、35、163 和 194，合计 590 份，包含登记的初始会话。原目录和非正式 AI 视图的去向见[迁位记录](Findings/原生产目录与会话迁移.json)。

[Find](Findings/验收/Find-逐页验收.json)、[Match](Findings/验收/Match-逐页验收.json)、[Build](Findings/验收/Build-逐页验收.json)、[X](Findings/验收/X-逐页验收.json) 四份收据逐页保存正式图名、原生图片、会话引用及最终 PowerPoint 导出图的像素摘要。419 页的独立候选与正式页逐像素一致。另在隔离目录重建 [195 张 Find 原生图](Findings/验收/Find-隔离重建像素.json)，与正式原图逐像素一致。183 张非 X 姿态页所画坐标均逐原子对上实际预测 SDF；107 张 Find 页使用的区域质心最大误差约 0.00001 Å。

全仓 14 个正式 PowerPoint 共 441 页，另登记补充表 1。19 张正文或补充图均有实际稿件引用。五份原有图集只变动文档创建者，另在《E2E结果》的两种批注作者登记部件中统一署名。正文、补充图的画面、备注和科学数据均已核对。[正式页与作者](Findings/验收/正式页与署名.json) · [变动的 Office 部件](Findings/正文补充署名核验.json) · [原项目受保护文件逐字节核查](Findings/验收/保护范围核验.json)。

## 独立审查和早期尝试

两轮独立审查覆盖代码结构及可维护性、中文注释与科学流程、数据与论文结论。之后只复核具体指出的问题。6VOH 的 D601 匹配页改用该次 Match 实际使用的 CA2 受体，38,529 个原子逐一对上冻结的受体坐标，模拟密度与实际显示的实验图分别标明。[6VOH 重开收据](../../画图/画图代码/BACKUP/X/findings-x-6voh-d601-identity-match-only-ca2/reopen.json)。7BSP 的图注分别报告全分子和末端磷酸的变化。7BXU 和 7X7Y 的两张 X 姿态页保留原排名，补记被画姿态的核糖反转。11 页单候选的后验配对说明已修正。

第一次隔离重建 Find 因重复载入共享视图超时。按具名生产目录复用初始会话后，全部 195 张独立重建通过。Match 和 Build 共 118 个页面的 ChimeraX 命令以页面自身为起点，针对 Windows 长路径核查所有相对输入输出，并在隔离副本从实际入口写出 PNG 和 CXS。7LEP 与 9E1T 共八张图在实际 ChimeraX 重建后逐像素一致，八份重开的会话所含原子坐标、模型、相机及体密度与正式原件一致。[118 个入口及两个实例的原生复核](Findings/验收/CXC-二次复核.json)。各页可从 README 重开图与会话。原来 111 页、旧源文件和 485 个旧 CXS 已有历史全面 Git 保存。原始实验说明的内嵌旧相对路径按其[原始工作树上下文](Findings/验收/历史说明的链接语境.json)解析。

## 只读检查与测试命令

```powershell
D:/Anaconda/python.exe -X utf8 -B TOOLS/figure_runner/provenance.py --check
D:/Anaconda/python.exe -X utf8 -B TOOLS/figure_runner/run.py --figure findings-find-6ffc-b-702-clr-strict-gt-pose1
```

第一条检查全仓实际页与生产声明。第二条在临时目录独立生成一张候选页，各正式页 README 均有相应命令。正式版本和服务器全面恢复的核对方法见[精选 Git 重整记录](../git/2026-11-22-Findings图册.md)。
