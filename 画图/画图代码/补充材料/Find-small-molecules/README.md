# 小分子配体区域的检出表现

本图对应补充材料首节, 图名为 `stage1-small-molecule-performance`, 位于[结果图集](../../../PPT/stage1结果.pptx)第 1 页。三个面板依次展示语义 Dice 与实例级 PRAUC、逐 PDB 配对 Dice、实例级精确率与召回率。

在仓库根运行 `D:/Anaconda/python.exe -X utf8 -B "画图/画图代码/补充材料/Find-small-molecules/run.py"`。默认输出在根 temp 的独立构建目录。run.py 读取 figure.json 并复制正式页的中英文图注；build.py 调用[共享统计入口](../../正文/Fig3-result-Find/build.py)并选择 small；display.json 保留各面板的比例、间距及作者图例。共有输入与图内分位数的契约见[追溯](trace.md)。

`data/plot_data.json` 的 `cohorts.small` 保存 94 个 PDB 的 ids、三种方法的 values、条形均值和 bootstrap 区间、小提琴的密度、PDB 等权均值和 95% 自举区间、地图分辨率和逐 PDB 胜平负计数。source_reads.json 逐文件记录服务器绝对地址、字节数和 SHA-256。统计层 SVG/PDF/PNG 先于作者原生版式调整导出；最终采用字母、位置、图例与双语备注见 candidate.pptx。
