# Stage 1 正文图与小分子补图交接

2026-11-25 · `main` 工作树

## 当前采用的图

正文 Fig. 3 采用[《stage1结果》第 2 页](../../../画图/PPT/stage1结果.pptx)，稳定图名为 `stage1-overall-performance(v1)`。a–c 展示全部 179 个 PDB 的方法比较，d 展示 9NVS 全景及局部比较。正文沿用作者保存的双语图注。第 1 页 `stage1-small-molecule-performance` 是补图 1，94 个 PDB、821 个小分子实例；中英文补充材料均从这项评估开始。第 3、4 页分别对应严格匹配阈值和无显式 contour level 的补图 2、3。旧图集首页的八视图版本由 [BACKUP](../../../画图/PPT/BACKUP-other/BACKUP_Stage1_visualization.pptx) 保存。

## 继续调图时

[正文 Fig. 3 生产目录](../../../画图/画图代码/正文/Fig3-result-Find/README.md)维护统计计算和同类图的共享画法。`artists.py` 控制柱边、云左外缘和四分位线。`display.json` 记录正文统计面板的位置。[小分子补图](../../../画图/画图代码/补充材料/Find-small-molecules/README.md)复用正文计算，有独立的图名、入口和版式。

病例 d 的七幅原图、裁切和连接线见正文生产目录的 `case/`。作者本次将病例组上移 4.5 磅，三列标题改为 11 磅粗体，并微调了 A1B32 标签的横向位置。`case/layout.json` 控制组宽和位置；标题和位点的手调文本框直接保存在 `case/panel-d.xml`。PowerPoint 对内外坐标分别舍入，组宽变化时按作者外框宽高比换算高度。正式页的科学数值见[本图 trace](../../../画图/画图代码/正文/Fig3-result-Find/trace.md)。

## 验收与复现

在仓库根目录运行以下命令，每次使用新的空构建目录。第一个命令从正式科学入口重算，第二个命令在相同 PowerPoint 环境中按稳定图名比较两页。

```powershell
D:/Anaconda/python.exe -X utf8 -B "画图/画图代码/正文/Fig3-result-Find/run.py" --build temp/fig3-rebuild
D:/Anaconda/python.exe -X utf8 -B TOOLS/figure_runner/ops/compare_page.py --candidate temp/fig3-rebuild/candidate.pptx --author "画图/PPT/stage1结果.pptx" --figure "stage1-overall-performance(v1)" --width 2400 --build temp/fig3-check
```

作者本次保存的正式图集 SHA-256 为 `4f47362e407650aabe7be57a57bc95ec0ad16afe9874b38dfa305aaf0583270c`。2400 × 2218 像素全页比较差异为 0。逐 PDB 绘图数据、科学输入摘要和 9NVS 核数结果在布局修改前后逐字节相同。七幅病例媒体及裁切保留，古法 CXS 沿用原资产。本次提交范围外的《Method总图》保留在工作区，备注文字一致，保存记录和备注分段有变化。
