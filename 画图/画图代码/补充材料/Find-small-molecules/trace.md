# 小分子 Find 评估的范围和来源

采用[正文 Fig3 的共同科学定义](../../正文/Fig3-result-Find/trace.md)。名单来自服务器 `/storage/penghongen/AdaLigand_stage1_inference/small_molecule_only/test_0/provenance.json` 的 cohort_pdb_ids, 94 个 PDB 含 821 个真实小分子实例。各 PDB 逐实例类别取自 `/storage/penghongen/AdaLigand/Ori_Data/parse/<pdb>/occurrences.jsonl`。受体来源及历史 release 见 [Find](../../../../追溯文档/source/Find.md) 和 [CryoAtom2](../../../../追溯文档/source/CryoAtom2受体.md), Emap2lig 条件见[显式 level](../../../../追溯文档/source/Emap2lig-level.md)。

在原预测候选和全部真实实例的交集矩阵上, 以双向覆盖至少 0.3 确定候选的类别归属。忽略归属于其他类别的预测, 保留背景假阳性及重复预测。Dice 比较体素并集；PRAUC 扫描原合格候选的评分断点；精确率和召回率在最终 selected 候选上做最大一对一匹配。所有组保留同一 PDB 顺序, 组均值为 PDB 等权均值。a 和 c 的 95% 区间来自 10,000 次 PDB bootstrap, 种子 20260922。b 的横纵坐标分别为 Emap2lig-Find 和 LigandSeek-Find (CA2) 的语义 Dice, 颜色为分辨率 (Å)。c 的小提琴使用 Scott 带宽, 图形止于观测范围, 空心圆和误差线为逐 PDB 等权均值和 95% 自举区间。

按 Emap2lig-Find、LigandSeek-Find (CA2)、LigandSeek-Find (GT) 的顺序, 平均 Dice 为 0.356、0.482、0.576, 平均实例级 PRAUC 为 0.483、0.573、0.701, 平均精确率为 0.310、0.598、0.739, 平均召回率为 0.553、0.626、0.698。配对 Dice 中 CA2 得分较高、相等、较低的 PDB 数为 68、7、19。所有数值来自共用入口的原件读取与逐 PDB 汇总。
