# 论文草稿与 Word 双向转换

这组工具将 Markdown 编译为两种 Word 版式。Nature 版采用作者确认的 `main_1119.docx` Results 段落和标题格式，Operation 阅读版参照 `D:/OneDrive/Operation.docx`。两种 Word 都能用 `word_to_md.py` 转回 Markdown，保留图表、公式与引用。运行入口位于 `TOOLS/word/`，固定依赖位于 `TOOLS/runtime/.manuscript_deps/`。脚本从自身位置定位项目根。PPT 图集导图需要本机安装 Microsoft PowerPoint。

## 文件与产物

```text
论文草稿/
├─ 论文草稿.md                 # 默认 Markdown 输入，仍由作者维护
├─ draft.md                  # 与中文稿含义同步的英文源稿
├─ RULES/                    # 术语、翻译及同步工作规则，不定义转换语法
├─ TOOLS/word/md_to_word.py              # Markdown → Nature Word
├─ TOOLS/word/md_to_word_operation.py    # Markdown → Operation 阅读版 Word
├─ TOOLS/word/word_to_md.py              # Word → Markdown 命令入口
├─ TOOLS/word/manuscript_conversion.py   # 双向转换实现
├─ TOOLS/word/endnote_citations.py       # EndNote 临时引文和原生字段回转
├─ TOOLS/word/nature_article.csl         # Pandoc 旧模式的参考文献样式
├─ 画图/PPT/总览图.pptx             # 可引用的成品图片图集之一
├─ TOOLS/ppt/ppt_figures.py      # 读取图名批注、备注并裁边导图
├─ TOOLS/ppt/export_slide.ps1    # 调用本机 PowerPoint 导出指定页
├─ TOOLS/word/snapshot_open_word.ps1 # 读取 Word 中已打开的版式文件
├─ TOOLS/word/test_roundtrip.py   # 可再生的往返测试
├─ references.bib             # 初次建库来源和 Pandoc 旧模式所用的 BibTeX
├─ references.endnote/        # LigandSeek.enl、LigandSeek.Data 和全库 XML 导出
├─ 论文草稿.nature.docx        # 默认 Word 输出
├─ 论文草稿.operation.docx     # 阅读版 Word 输出
├─ draft.nature.docx          # 英文 Nature Word
├─ draft.operation.docx       # 英文阅读版 Word
├─ 论文草稿.from_word.md       # 默认回转输出，不覆盖原草稿
├─ manuscript_assets/images/  # Word 中的图片回转时导出的原始文件
└─ temp/                     # 所有测试与渲染中间文件
```

默认命令：

```powershell
python TOOLS/word/md_to_word.py
python TOOLS/word/md_to_word_operation.py
python TOOLS/word/word_to_md.py
```

英文稿使用同样的两个入口，并显式选择英文 PPT 图注：

```powershell
python TOOLS/word/md_to_word.py draft.md --english
python TOOLS/word/md_to_word_operation.py draft.md --english
```

输入文件名决定默认输出名；以上命令分别生成 `draft.nature.docx` 和 `draft.operation.docx`。`--english` 只选择 PPT 备注中的英文图注，不翻译正文、表格或图内文字，也不根据文件名推断图注语言。正文和图内文字由写作流程维护，规则见 [默认工作流](../../RULES/默认工作流.md)。

处理其他文件时可指定输入和输出，例如：

```powershell
python TOOLS/word/md_to_word.py 文章.md --output 文章.nature.docx --endnote-xml references.endnote/records.xml
python TOOLS/word/md_to_word_operation.py 文章.md --output 文章.operation.docx --reference D:/OneDrive/Operation.docx
python TOOLS/word/md_to_word_operation.py 文章.md --output 文章.operation.docx --image-align right --image-size original
python TOOLS/word/word_to_md.py 文章.nature.docx --output 文章.from_word.md
python TOOLS/word/word_to_md.py 文章.operation.docx --output 文章.operation.from_word.md
```

三个命令都不覆盖输入文件。Word 转回 Markdown 时，图片保存到输出 Markdown 所在目录的 `manuscript_assets/images/`；内容相同的图片复用已有文件，Word 中新增或替换的图片写入新文件。

Markdown → Word 会先在 `temp/` 完成排版、写入图集标记并检查 DOCX，再发布到输出路径。默认输出与 `temp/` 位于同一磁盘，替换时不会留下半成品；若目标 Word 被占用，命令会报出完整新稿在 `temp/pending_*.docx` 中的路径。关闭目标 Word 后重新运行，或用 `--output` 指定新文件名即可。

两种 Markdown → Word 版式的独立图片默认居中，并在保持长宽比的前提下放大至版心可容纳的最大尺寸，同时按相邻图注的字号、行距和文字长度估计所需高度。独立图片段落采用单倍行距和零段前、段后间距；适配尺寸时图片与图注保持相邻。可用 `--image-align left|center|right` 改变位置，用 `--image-size original` 保留转换器的原插入尺寸。

中文模板启用行网格时，图注高度估计计入实际网格行高，并以页面可容纳的完整网格行数预留空间；图与图注仍按同一默认适配规则放置，不需要逐图固定宽度。

阅读代码可先看三个命令入口，再看 `manuscript_conversion.py` 的双向主流程；`ppt_figures.py` 只负责 PPT 图名、备注和导图。

## Markdown 写法

### 论文标题、作者、单位与通讯信息

在 Abstract 前使用以下四种自定义段落样式, 文字直接维护在 Markdown 中。两个编译入口均读取这些段落, 不额外读取老板的 Word 文件, 也不根据文件名自动添加开头。未写这些段落的正文或补充材料保持原有行为。

```markdown
::: {custom-style="Manuscript Title"}
**Automated ligand model building in Cryo-EM maps using LigandSeek**
:::

::: {custom-style="Manuscript Authors"}
Hongen Peng, xxx, Jianyi Yang\*
:::

::: {custom-style="Manuscript Affiliation"}
MOE Frontiers Science Center for Nonlinear Expectations, Research Center for Mathematics and Interdisciplinary Sciences, Shandong University, Qingdao, China.
:::

::: {custom-style="Manuscript Correspondence"}
\*Corresponding author: yangjy@sdu.edu.cn
:::

# Abstract
```

四种段落均使用 Times New Roman，首行顶格、段前 0 磅、段后 6 磅。论文题名用 14 磅粗体、双倍行距，署名、单位和通讯信息用 12 磅、1.5 倍行距。Nature 版四段都两端对齐。Operation 版署名居中，其余三段两端对齐。每段内部不拆页，前三段与下段保持同页，通讯信息可与 Abstract 分页。四种样式独立于章节标题层级。

`\*` 表示普通星号, 不会变成列表标记、斜体或上标。`xxx` 是作者保留的署名占位符。Word 回转保留四种 `custom-style` 和 Word 中实际保存的文字, 再次编译恢复相同格式; Word 中修改署名后回转, 不从旧 Markdown 或老板文档恢复原署名。

阅读实现时先看 `manuscript_conversion.py::_format_content_paragraphs` 的开头排版, 再看 `_remove_generated_styles` 的回转保留。验证入口为 `python -X utf8 -B TOOLS/word/test_front_matter.py`, 覆盖两种版式、两次连续回转、Word 手工修改署名及无开头稿件。

### 图片与 PPT 图集

普通图片可用 Markdown 图片语法，也可用 `&&"绝对路径"` 标记图片文件：

```markdown
![图 1：方法概览](&&"C:/Users/15919/Desktop/figures/overview.png")
```

PPT 图集采用一页一图。将引用独立写在一行，双引号内是 PPT 路径，竖线后是该 PPT 中的图名：

```markdown
{{pptfig:"画图/PPT/总览图.pptx"|fig-overview}}
{{pptfig:"C:/Users/15919/Desktop/other_figures.pptx"|fig-model}}
```

需要为某张图预留完整多段图注的空间时，可在同一指令末尾指定显示宽度，单位为英寸：

```markdown
{{pptfig:"画图/LigandSeek2_vs_LigandSeek1.pptx"|ligandseek2-vs-ligandseek1|width=5.6in}}
```

`width` 必须为大于零且不超过版心的数值。指定后，两种 Word 版式都在默认图片排版结束后采用该宽度，并按原宽高比调整高度；图片与紧邻的全部图注段落保持同页，最后一段图注不牵连后文。应按图与完整图注可共同容纳于一页的大小选择宽度。不指定 `width` 的图片继续使用默认尺寸和图注排版规则。Word 回转恢复原指令中的宽度参数；Word 内改图时，参数随 `pptfig-edited` 来源说明保留。

同一篇 Markdown 可引用多个 PPT。相对路径以这篇 Markdown 所在目录为基准，绝对路径直接使用。每张图在所属 PPT 的一条批注中写 `@@fig-overview` 这样的图名；去掉首尾空白后整条批注必须是 `@@` 加图名。同一篇文章所涉及的全部 PPT 中图名必须唯一，包括这些 PPT 中尚未插入正文的已命名页面。图名不含空白、逗号、竖线或花括号。跨 PPT 重复会在导图前报错，并列出冲突图名和文件。其他批注只保存数据来源、服务器路径与绘图代码等追溯信息，不进入正文。

该页备注只写图注内容，不手写“图 X｜”或 `Fig. X |`。同一页可同时保存中文和英文图注，中文在前，英文在独立的 `ENGLISH:` 行之后：

```text
Find–Match–Build 工作流程。中文图注的其余内容。
ENGLISH：
Find–Match–Build workflow. The remaining English caption.
```

| PPT 备注 | 默认编译 | 带 `--english` 编译 |
|---|---|---|
| 含有效的 `ENGLISH:` 或 `ENGLISH：` 独立行 | 使用标记之前的中文部分 | 使用标记之后的英文部分 |
| 不含有效标记 | 使用原备注全文 | 使用原备注全文，兼容旧图集 |

标记必须为大写 `ENGLISH`，冒号可为半角或全角；行首、冒号后允许空格或制表符。冒号后必须有实际换行，支持 LF、CRLF 和 CR；字面字符 `\n`、正文句内出现的 `ENGLISH:`、以及没有换行的末尾标记均不分区。存在多个标记时以第一个有效标记分区。所选部分为空时提示并只插入图片，不自动回退到另一语言。

备注中的公式沿用 Markdown 的 `$...$` 写法，选定图注语言后再转换为 Word 原生公式。含公式的图注仍使用所属版式的图注格式；阅读版为 9 磅文字、单倍行距，不因原生公式不出现在普通段落文本中而改用正文格式。

转换器按 Markdown 中 `pptfig` 插图指令的出现顺序从 1 编号，在图片下方生成 `Fig. N | 所选图注`，加粗图号与所选图注的首句标题，图注段落使用正体。尚存的旧编号前缀在选择语言后自动移除，避免两套编号。两种 Word 版式使用同一编号规则。未引用的空白草稿页不要求填写图名或备注；同一图名只插入一次，再次提及使用正文引用。

图注标题之后，每段开头的小写面板字母、字母范围或并列标识自动加粗，两种语言与两种 Word 版式均适用。识别 `a,`、`a，`、`a、`、`a-c,`、`d–f,`、`e, f,`、`a-c, d, f–h,` 等形式，允许字母前有空格或制表符，也允许范围分隔符两侧有空格，如 `a – c,`；每个字母或完整范围分别加粗，保留原范围分隔符及空格，并列逗号、顿号及它们两侧的空格保持原格式，后面的逗号和说明文字保持原格式。正文中的普通字母与公式不受影响；备注中已有的 `**a**`、`**a–c**` 加粗标记沿用 Markdown 解析。此格式与 Nature 已发表论文的图注一致，例如[该论文的 Fig. 2](https://www.nature.com/articles/s41586-025-09430-z#Fig2)，属于允许的展示格式，不作为新增投稿硬性要求。

正文用图名引用，省去 PPT 路径和手写图号：

```markdown
网络结构见 {{figref:fig-method-v4}}。
定位结果见 {{figref:stage1-main-sixpanel|a,b}}。
案例对照见 {{figref:stage1-fourcase-main|a–d}}。
端到端案例见 {{figref:e2e-flow-9llg,e2e-flow-9bjj,e2e-flow-30ga}}。
```

在当前草稿中，上述引用分别显示 `Fig. 2`、`Fig. 3a, b`、`Fig. 4a–d` 和 `Figs. 12–14`。`figref` 使用去掉批注开头 `@@` 后的完整图名；面板用小写字母，以逗号列举或用 `–`/`-` 表示范围。组合引用按给定图名顺序输出，连续升序编号合并为范围；组合引用不附带面板，需引用面板时分别书写。图名必须在这篇 Markdown 中有插图定义，允许正文引用位于插图之前。图号由插图位置决定，正文引用次数不影响编号。代码中的 `figref` 示例保持原文，不参与解析。

Word 回转会恢复 `figref` 图名引用；再次转换时依据新的插图顺序重新编号。直接在 Word 中改图后生成的 `pptfig-edited` 来源注释也保留图名和编号资格；保留该注释即可继续引用该图。普通 Markdown 图片沿用现有行为，不纳入 PPT 图集的自动编号。

引用另一份 Markdown 中的图时，在 `figref` 前加上目标稿件路径：

```markdown
正文对照见 {{draft.md|figref:stage1-overall-performance(v1)|a,d}}。
其他补图见 {{../补充材料.md|figref:stage1-additional-analysis}}。
```

路径指向定义插图的 Markdown，不是 PPT；相对路径以当前 Markdown 所在目录为基准，与 Word 输出位置无关。推荐使用 `/` 分隔目录，中文和空格路径均可。图名、面板和同一目标稿件内的组合引用沿用本稿语法，例如 `{{draft.md|figref:fig-a,fig-b}}`。仍显示 `Fig. N`／`Figs. N–M`，不添加新的正文或补充前缀，不改图注。

跨文件引用只读取目标稿件的 `pptfig`／`pptfig-edited` 定义，并按目标稿件插图顺序查号；不导出或插入目标图，也不递归编译目标全文。本次编译的预检和正式生成共用同一份目标图号快照；目标稿件换序后，重新编译即可更新引用。本稿图号保持独立，没有路径的旧 `figref` 仍只查本稿，不自动到其他文件寻找缺失图名。路径不存在、目标图未定义或重复插图均报错。

Word 使用原有 `MDFIGREF_` 字符样式保存引用。本稿标记保持原字面量；跨文件标记保存 `literal`（完整引用，如 `{{draft.md|figref:stage1-overall-performance(v1)|a,d}}`）和 `source`（被引用 Markdown 的解析后绝对路径）。Word 回转时按输出 Markdown 的目录重算相对路径；跨盘无法表示相对路径时保留绝对路径，与现有 PPT 回转行为一致。无需稿件角色、外部配置或人工图号表。

阅读实现时先看 `manuscript_conversion.py::_encode_references` 的外稿图号读取与样式保存，再看 `_remove_generated_styles` 的路径回转；两者分别由 `markdown_to_word` 和 `word_to_markdown` 调用。独立测试入口为 `python -X utf8 -B TOOLS/word/test_cross_file_figrefs.py`，覆盖独立编号、路径、换序、错误及两种 Word 版式往返；测试只在 `temp/` 合成夹具，不打开 Office 或改论文 PPT。

英文图号和首句标题加粗采用 Nature 论文常见的展示格式，格式依据见 [Nature 初次投稿说明](https://www.nature.com/nature/for-authors/initial-submission)。转换器只处理语言选择、编号、引用和格式，不翻译或润色正文与图注；文字规范见[翻译与同步规则](../../RULES/翻译与同步规则.md)。

转换器按 PPT 的页面顺序读取每页关联的图名批注和备注。例如，删页后显示为第 1 页的幻灯片仍可能存放在 `slide10.xml`，导图时按显示页码向 PowerPoint 取图。每份已保存的图集先复制到 `temp/`，图名、备注和成品图都从该次副本读取。导图通常只启动一次进程，按图集批量导出清晰 PNG 并裁掉页边留白。PowerPoint 只打开和关闭临时副本，编译完成后自动清理副本。正在编辑原 PPT 时，保存后重新编译即可取得最新内容。

生成的 Word 图片保留原 PPT 路径、图名标记及最终完整图注的规范 XML 基线，基线包括原生公式和格式。图片与全部图注均未修改时，回转仍恢复原来的 `{{pptfig:"路径"|图名}}`，并移除属于该图的实际图注段，避免重新编译时重复。恢复依据图注样式识别段落，不按段落数量跳过正文。

PNG 仅重新编码或变更元数据，而解码像素、透明度及 Word 中的视觉尺寸保持一致时，仍按原图恢复图集引用，不误记为 `pptfig-edited`。

如果在 Word 中修改图集图片或任一图注段，回转会保存 Word 图片和完整图注，并在图片上方写入 `pptfig-edited` 来源注释，保留原 PPT 路径、图名及显式宽度。图注写成带 `figure-name` 的 `::: {.ppt-figure-caption}` Markdown 段落块；再次编译保留图注样式、原生公式和自动图号。旧 Word 若没有图注基线，同样保留 Word 图及图注。之后要把修改重新纳入图集，需要在所属 PPT 中更新图片或备注。

PowerPoint 临时失去 COM 对象时，导图会重新打开临时副本，最多尝试三次。若图片已成功导出，但 PowerPoint 在关闭临时副本时出错，转换器会提示并继续；若图片没有成功导出，则报告实际导出错误，不会写出缺图的 Word。

### 表格

普通表格使用 Markdown 管道表格：

```markdown
| 指标 | 方法 A | 方法 B |
|:-----|-------:|-------:|
| 成功率 | 0.81 | 0.84 |
```

合并单元格使用内嵌 HTML 表格。`rowspan` 是跨行数，`colspan` 是跨列数；`caption` 是表题：

```html
<table>
<caption>表 1：实验分组</caption>
<tr><th colspan="2">分组信息</th><th>结果</th></tr>
<tr><td rowspan="2">A</td><td>甲</td><td>0.81</td></tr>
<tr><td>乙</td><td>0.84</td></tr>
</table>
```

需要紧凑的三线表时，在 HTML 表格上写 `data-layout="booktabs"`。这类表格采用 Times New Roman、10 磅、单倍行距；首列左对齐，其余列居中，单元格不换行。上下横线为 0.75 磅，表头下方及分组间横线为 0.5 磅，无纵线和底纹；整表与紧邻的表注保持同页。列宽由 `<colgroup>` 的百分比决定。正文、普通表格和两种 Word 版式的其余规则保持原样。

表题只写在 `<caption>` 中。表注独立放在表后的 `<p class="table-note">` 中，采用 9 磅、单倍行距、零首行缩进。组标题行用 `class="table-group"`，合并及斜体仍通过 HTML 表达。表内及表注中的 `$...$` 公式转换为 Word 原生公式，表内公式为 10 磅，表注公式为 9 磅；数字精度、粗体及 `<u>...</u>` 下划线以源稿为准。

```html
<table data-layout="booktabs">
<caption>Table 3 | Detection performance.</caption>
<colgroup><col style="width: 28%"/><col style="width: 36%"/><col style="width: 36%"/></colgroup>
<thead><tr><th>Model</th><th>Dice</th><th>$\mathrm{PRAUC}_{0.3}$</th></tr></thead>
<tbody>
<tr class="table-group"><td colspan="3"><em>All ligands</em></td></tr>
<tr><td>LigandSeek</td><td>0.355</td><td>0.440</td></tr>
<tr><td>LigandSeek2-Find</td><td><strong>0.477</strong></td><td><strong>0.541</strong></td></tr>
</tbody>
</table>
<p class="table-note">Values are PDB-equal macro means. Bold values indicate the best result within each group.</p>
```

Word 回转保留三线表标记、列宽和组标题，以 Word 中的实际文字、粗体及合并关系为准。表注回转为 `::: {.table-note}` Markdown 段落块；这种写法与上述 HTML 表注一样可以重新编译。三线表的排版来源标记保存在 Word 的表格说明中。

需要外框和统计组分隔线时，可在三线表上增加 `data-outline="box"` 及 `data-col-rules="2,6"`：外框为 0.75 磅，指定列之后的竖线为 0.5 磅。列号从 1 开始，按未合并的实际列计数；例如十列表的第 2、6 列后分别分隔构象条件、CA2 和 GT。在分组开始的 `<tr>` 上写 `class="table-divider"`，增加一条 0.5 磅横线。以上选项均随 Word 回转保留。

`data-pagination="rows"` 允许按完整表行分页，并清除格内段落的“与下段同页”等约束，避免 Word 编辑模式在表格左侧显示分页标记；重复表头和同行不拆页仍保留。采用此选项的短表应通过实际页面检查确认整表与表注同页。不指定时仍按默认规则保持整表与表注同页。

短表在页尾被拆开时，可加 `data-page-break="before"`，让表题与表格从新页开始；此选项随 Word 回转保留，不改变格内段落的分页标记设置。列宽回转保留小数百分比，避免多轮转换后列宽比例被整数截断。

XLSX 作为另一种表格输入来源，在 Markdown 中写一条导入指令。`path` 指向工作簿，`sheet` 指向工作表，`range` 是 Excel 单元格区域；省略后两项时分别使用首张工作表和已使用区域。默认将区域首行作为表头，设 `"header":false` 可关闭。

```markdown
<!-- xlsx-table {"path":"C:/Users/15919/Desktop/results.xlsx","sheet":"Sheet1","range":"A1:D8","caption":"表 2：主要结果"} -->
```

XLSX 中的合并关系会进入可编辑的 Word 表格。回转时以 Word 中的实际单元格内容为准：无合并的表格写成管道表格，有合并的表格写成 HTML 表格；不会改写原 XLSX 文件。PDF 表格不在输入范围内。

### 文献引用

两个 Word 排版入口都默认使用 EndNote。Word 的字号、标题和图表版式由编译入口决定。引文与文末列表由 EndNote 的输出样式决定，默认采用 `Nature LigandSeek`。它沿用 EndNote 的 Nature 样式，并在会议论文条目中保留题名。

```markdown
已有研究给出了相关背景[@bai2015cryo; @jamali2024modelangelo]。
```

1. 在 EndNote 打开 `references.endnote/LigandSeek.enl`。`LigandSeek.Data` 与 `.enl` 放在同一个目录。编译器读取 `references.endnote/records.xml`，用 EndNote 条目的 `Label` 匹配 Markdown 的 `@key`。首次在新电脑使用时，将 `Nature LigandSeek.ens` 放到 EndNote 的 Styles 文件夹，在 Word 的 **Select Another Style** 中选用一次，并在 EndNote 的 **Edit → Preferences → Temporary Citations** 将左右分隔符设为 `⟦` 和 `⟧`，记录号标记用 `#`，前缀标记用 `\`。当前电脑已完成设置。
2. 用任一入口编译 Markdown。在 Word 打开新建文档，于 **EndNote 2025** 选项卡点一次 **Update Citations and Bibliography**，然后保存。EndNote 把临时引文变成活引用并生成文末参考文献。Word 显示字段代码时，用 `Alt+F9` 切换到引文结果。
3. 在 Word 编辑正文，通过 **Insert Citation** 增加引文，通过 **Edit & Manage Citation(s)** 修改或移除引用。编辑条目题名、作者或 DOI 时，在 EndNote 库内更新该条目。更新引用后保存 Word，再用 `word_to_md.py` 回转。
4. 回转稿的普通引用沿用 `[@key]`。含前后缀、页码、显示选项或库快照之外的引用，会在引文旁保存 `endnote-field` 属性。它保存该处实际 Word 字段，重编译时可以继续编辑。合并单元格的 HTML 表格用 `data-endnote-markdown` 保存引文。末尾的 `endnote-layout` 注释记录当前 EndNote 输出样式和文献表设置。复制回转稿时一并保留这些内容。

在 Word 插入 EndNote 库现有条目时，可以直接回转和重编译。要在 Markdown 中用一个新的普通 `[@key]` 手写引用，给库记录设置唯一 `Label`，然后用 EndNote 的 **File → Export** 导出 XML，取消勾选 **Export Selected References**，更新 `records.xml`。两个方向都可指定 `--endnote-xml` 读取另一个库的导出文件。库合并、迁移或重导入会改变记录号，需要重新导出。EndNote 按当前打开的库解析临时引文。

旧版 Word 的上标文字及其字符样式仍可回转。需要编译旧版静态引用时使用 `--citation-engine pandoc`，并在需要时指定 `--bib`。单独指定 `--bib` 也会选用旧模式。旧模式生成的列表来自 BibTeX 和 `nature_article.csl`。Word 中更新后的文献条目由 EndNote 库维护。

回转使用 Word 保存的正文内容及引用字段，并沿用现有图表与公式规则。Word 的审阅批注和修订历史由原工作稿保存。按《Nature》主刊的格式要求投稿时，从完成的工作稿用 **Convert to Plain Text** 生成提交副本。 [Nature 格式指南](https://www.nature.com/nature/for-authors/formatting-guide#References)

阅读实现时依次查看 `endnote_citations.py` 的 `prepare_citations`、`write_citations` 和 `read_citations`。第一步根据 Label 决定临时引文，第二步使用与公式花括号分开的 `⟦…⟧` 写入 Word，第三步读取 `EN.CITE` 和 `EN.REFLIST` 字段，按 Word 的实际内容回转。

### 公式

```markdown
行内公式为 $E=mc^2$。

$$
L = L_1 + L_2
$$
```

行内 `$...$` 和块级 `$$...$$` 公式转换为 Word 可编辑公式。多行公式保留明确的换行和对齐点；下括号使用 Word 可伸展的原生公式结构。极长的独立公式才缩小字号，其余公式沿用正文大小。Markdown 中相邻的正文行各自成为 Word 段落，段间留白，正文首行缩进两个汉字宽度。

### Nature 与 Operation 的正文和标题

Nature 版使用 A4 纸，四边页边距 2.54 cm，关闭行号。普通正文使用 Times New Roman 12 磅、双倍行距、两端对齐，首行缩进两字（24 磅），段前 0 磅、段后 6 磅。独立公式居中，图注两端对齐、12 磅单倍行距。表格另起一页，表题与表体同页。

Markdown 中的井号数决定 Word 的标题级别。前三个级别都用 12 磅、双倍行距、两端对齐、首行顶格、段后 6 磅，并与下段同页。下表中的参考稿文字只用于辨认样式。编译时保留输入稿的标题文字与层级。

| Markdown | Word 样式 | 字形 | 段前 | 参考稿示例 |
| --- | --- | --- | --- | --- |
| `#` | 标题 1 | 粗体 | 12 磅 | Results |
| `##` | 标题 2 | 粗体 | 12 磅 | Overview of LigandSeek |
| `###` | 标题 3 | 斜体 | 0 磅 | LigandSeek assign ligand types and builds ligand structures accurately. |

Operation 版沿用 `D:/OneDrive/Operation.docx` 的 A4 页面和标题层级，四边页边距为 2.54 cm。阅读版正文为 10.5 磅、1.5 倍行距和 6 磅段后间距，图注与表注使用华文仿宋、9 磅、单倍行距。一级至六级标题均有独立样式，默认隐藏模板中的自动章节编号。

Operation 版式文件若被 Word 独占锁定，转换器会从当前打开的文档读取临时版式副本，不会保存或关闭该文档。若有多个同名文档同时打开，无法确定使用哪一份时会提示关闭多余文档，或用 `--reference` 指定另一份可读取的版式文件。

Operation 表格单元格采用零首行缩进、单倍行距和 3 磅段后间距，不继承正文的两字缩进及 1.5 倍行距；同一表行不拆跨页，表头仍按原规则重复。这只改变表格排版，不改变单元格文字、数值或正文。

两种版式中，七列及以上的宽表采用 9 磅文字、左对齐、零首行缩进、单倍行距和 3 磅段后间距，并保持同一数据行不拆跨页。包括表头在内不超过八行的短宽表保持整表与表注同页；更长的宽表可在完整行之间分页。双行合并表头在 HTML 表格中用 `<thead>` 包围，两行均在续页重复；`<colgroup>` 可指定列宽比例。宽表保留全部数值精度，较少列的表格沿用各自版式。

## 当前图表的说明与重建

图表按 Figure 维护。`画图/画图代码/正文/`、`补充材料/`、`BACKUP/` 下每个图目录声明自己的完整图名、图集和入口；只有作者指定的补充 Fig6~8、Fig9~10 合为一个执行单元。表格也拥有独立目录。正文独立数字只有 [claim 文字说明](../../追溯文档/claim/README.md)，不进入绘图代码。

原实验生产事实见 [source 说明](../../追溯文档/source/README.md)，每图的输入、口径及实际命令见本图 `trace.md`。PPT 的 `@@图名` 保持不变；`TRACE v3` 只指向该图目录的 `trace.md` 和 README，不重复实验解释。备注继续维护作者当前双语图注。

```powershell
D:/Anaconda/python.exe -X utf8 -B TOOLS/figure_runner/provenance.py --check
D:/Anaconda/python.exe -X utf8 -B TOOLS/figure_runner/provenance.py --sync
D:/Anaconda/python.exe -X utf8 -B TOOLS/figure_runner/run.py --figure "正文/Fig6-result-E2E"
D:/Anaconda/python.exe -X utf8 -B TOOLS/figure_runner/run.py --all
```

`--check` 只读；`--sync` 只改专用来源批注，本次比较副本放根 temp。运行器按声明逐图计算，不把整个 stage 作为一个统计包。候选只写本次 temp，不覆盖正式图集。两张流程示意从当前作者设计和必要媒体组合，其余图按各自科学入口读取原件。工具的完整职责见 [运行器说明](../figure_runner/README.md)。

所有 PPT 统一放 `画图/PPT/`。Word 隐藏来源和 Markdown 引用应直接指向这里，不建立旧路径兼容层。当前作者会话的保留和最小兼容修改遵循 [论文追溯与文件管理总则](../../RULES/论文追溯与文件管理总则.md)；保留的 CXS 不进入精选 Git，纳入 [服务器全面 Git](../sync-to-server/README.md)。

## 往返检查

先运行 Word 转 Markdown，再把回转的 Markdown 转成第二份 Word，最后再次转回 Markdown：

```powershell
python TOOLS/word/md_to_word.py 论文草稿.from_word.md --output second.docx
python TOOLS/word/word_to_md.py second.docx --output second.md
```

在当前草稿以及覆盖三种表格来源、公式、普通图片、PPT 图集和文献引用的测试稿中，第一次与第二次回转的 Markdown 内容完全一致。PPT 测试还覆盖多 PPT 唯一图名、自动编号、正文面板与多图引用、插图重排、图注、Word 内改图、缺失图名和跨 PPT 重复图名。测试记录见 [本轮验收记录](../../talk/refactor/执行日志.md)。

也可随时运行自动检查：

```powershell
python TOOLS/word/test_roundtrip.py
python TOOLS/word/test_english_captions.py
```

英文图注测试固定导出图片以隔离 Office 桌面状态，使用正式 Word 转换流程覆盖两种版式、标记边界、旧备注兼容、原生公式图注、图号及首句格式、图名引用和英文回转。真实 Office 导图另由往返集成测试及文稿编译验证。

测试、媒体提取与版面检查产生的临时文件统一放在 `temp/` 中；稳定输出和 Word 回转所引用的图片仍放在文稿所在目录。


### 图页后的明确留白

图与完整图注同页后还需保留页尾空白时，可在该`pptfig`定义后加入Pandoc支持的Word原生分页控制，让后文从新页开始，而不缩小图形或图注。以下控制段只有1磅高度，不增加可见文字；它仅针对Word输出，不改变数据、图名或图注。

```{=openxml}
<w:p><w:pPr><w:pageBreakBefore/><w:spacing w:before="0" w:after="0" w:line="20" w:lineRule="exact"/></w:pPr></w:p>
```
