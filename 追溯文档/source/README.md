# 论文实际使用的服务器原件

这里回答“图、表和正文数字究竟来自服务器的什么文件”。先按下表选择实验，再看对应说明中的原命令、配置、模型、划分、排序和失败记录。每张图的筛选、统计和完整绘图命令放在该 Figure 目录的 `trace.md`；独立数字的算式放在 [`../claim/`](../claim/)。

| 类别 | 阅读入口 | 要区分的条件 |
| --- | --- | --- |
| 内部 Find | [Find.md](Find.md) | GT 与 CryoAtom2；全配体与全部小分子；主模型与输入消融 |
| 内部 Match | [Match.md](Match.md) | 完整模型与三个输入消融；前景评价与精确 SMILES 身份评价 |
| 内部 Build | [Build.md](Build.md) | GT/CA2、Centre/Envelope、官方/无密度/DG；标准 446 实例与共同交集 235 实例 |
| 外部 Emap2lig 无 level | [Emap2lig-nolevel.md](Emap2lig-nolevel.md) | 原输入未显式传 EMDB 推荐 level；仅当前对应补图使用 |
| 外部 Emap2lig 显式 level | [Emap2lig-level.md](Emap2lig-level.md) | 输入推荐 L，官方应用 L/2；保留原过滤和失败资格 |
| 外部 EMERALD-ID | [EMERALD-ID.md](EMERALD-ID.md) | 原查询结果、有效身份、失败状态及原文件时间 |

共同输入见 [原始输入.md](原始输入.md)、[CryoAtom2受体.md](CryoAtom2受体.md)。端到端必须分清三套作用：[受控给定身份的 Find–Build](E2E-受控身份.md)、[实际全身份 Match 的计费与原四构象链](E2E-实际计费.md)、[作者展示所需的补齐构象](E2E-作者构象.md)。它们服务相同页面也不能合并成一份实验。全部沉积实例的 present 重原子原统计见 [重原子统计.md](重原子统计.md)。

配体发现的病例说明按结构单列，可从[历史配体 Findings 目录](Findings/README.md)按病例进入。正文图表和补充材料继续使用上列实验入口。

9WUP FAD 构象的 ChimeraX 后备图使用[Build 后备图的服务器来源](Build/README.md)。

## 本地原件与服务器逐字节核对

以下清单由服务器全面备份程序读取。本地地址相对于本文件。

<details><summary>展开实验说明和服务器原件的完整对应表</summary>

| 本地说明 | 服务器说明 |
| --- | --- |
| [原始输入.md](原始输入.md) | `/storage/penghongen/AdaLigand/Ori_Data/trace.md` |
| [Find.md](Find.md) | `/storage/penghongen/AdaLigand_stage1_inference/trace.md` |
| [Match.md](Match.md) | `/storage/penghongen/Matcher/trace.md` |
| [Build.md](Build.md) | `/storage/penghongen/PocketXMol/trace.md` |
| [Emap2lig-level.md](Emap2lig-level.md) | `/storage/penghongen/Emap2lig/contour_level_20261026/trace.md` |
| [Emap2lig-nolevel.md](Emap2lig-nolevel.md) | `/storage/penghongen/AdaLigand_stage1_inference/Emap2lig/official_find_li/trace.md` |
| [E2E-受控身份.md](E2E-受控身份.md) | `/storage/penghongen/Adaligand_E2E/test/test_0/trace.md` |
| [E2E-作者构象.md](E2E-作者构象.md) | `/storage/penghongen/Adaligand_E2E/actual_display_20261101/trace.md` |
| [重原子统计.md](重原子统计.md) | `/storage/penghongen/备份/原本所有tmp的备份/adaligand_ligand_stats_20260809_Oir8rJ/trace.md` |
| [CryoAtom2受体.md](CryoAtom2受体.md) | `/storage/penghongen/Adaligand_infered_receptor_data/cryoatom2/test_0_chain06/trace.md` |
| [E2E-实际计费.md](E2E-实际计费.md) | `/storage/penghongen/PocketXMol/final_evaluation/end_to_end/trace.md` |
| [8XXV-补建吲哚美辛.md](Findings/8XXV/8XXV-补建吲哚美辛.md) | `/storage/penghongen/LigandSeek/ligand_finding_v1/figures/8xxv/trace.md` |
| [9E1T-配体身份修订.md](Findings/9E1T/9E1T-配体身份修订.md) | `/storage/penghongen/LigandSeek/ligand_finding_v1/figures/9e1t/trace.md` |
| [GPR88-胞外密度.md](Findings/GPR88/GPR88-胞外密度.md) | `/storage/penghongen/LigandSeek/ligand_finding_v1/figures/gpr88/trace.md` |
| [BGT1-甾醇身份修订.md](Findings/BGT1/BGT1-甾醇身份修订.md) | `/storage/penghongen/LigandSeek/ligand_finding_v1/figures/bgt1/trace.md` |
| [8WJX-ADP姿态修订.md](Findings/8WJX/8WJX-ADP姿态修订.md) | `/storage/penghongen/LigandSeek/ligand_finding_v1/figures/8wjx/trace.md` |
| [9U9V-B40方向与手性.md](Findings/9U9V/9U9V-B40方向与手性.md) | `/storage/penghongen/LigandSeek/ligand_finding_v1/figures/9u9v/trace.md` |
| [7WDB-旧脂质中心匹配.md](Findings/7WDB/7WDB-旧脂质中心匹配.md) | `/storage/penghongen/LigandSeek/ligand_finding_v1/figures/7wdb/trace.md` |
| [9LK8-GABA方向修订.md](Findings/9LK8/9LK8-GABA方向修订.md) | `/storage/penghongen/LigandSeek/ligand_finding_v1/figures/9lk8/trace.md` |
| [8XO9-去甲肾上腺素姿态边界.md](Findings/8XO9/8XO9-去甲肾上腺素姿态边界.md) | `/storage/penghongen/LigandSeek/ligand_finding_v1/figures/8xo9/trace.md` |
| [8WJX-已知身份的两种中心.md](Findings/8WJX/8WJX-已知身份的两种中心.md) | `/storage/penghongen/LigandSeek/ligand_finding_v1/figures/8wjx-relaxed/trace.md` |
| [9U9V-已知身份的两种中心.md](Findings/9U9V/9U9V-已知身份的两种中心.md) | `/storage/penghongen/LigandSeek/ligand_finding_v1/figures/9u9v-relaxed/trace.md` |
| [9IYB-PG2位点与构型.md](Findings/9IYB/9IYB-PG2位点与构型.md) | `/storage/penghongen/LigandSeek/ligand_finding_v1/figures/9iyb/trace.md` |
| [8YYX-胆固醇漏建位点.md](Findings/8YYX/8YYX-胆固醇漏建位点.md) | `/storage/penghongen/LigandSeek/ligand_finding_v1/figures/8yyx/trace.md` |
| [9OTY-A1CEH姿态与手性.md](Findings/9OTY/9OTY-A1CEH姿态与手性.md) | `/storage/penghongen/LigandSeek/ligand_finding_v1/figures/9oty/trace.md` |
| [6FFC-胆固醇B702位点与手性.md](Findings/6FFC/6FFC-胆固醇B702位点与手性.md) | `/storage/penghongen/LigandSeek/ligand_finding_v1/figures/6ffc/trace.md` |
| [6E1H-游离与共价胆固醇.md](Findings/6E1H/6E1H-游离与共价胆固醇.md) | `/storage/penghongen/LigandSeek/ligand_finding_v1/figures/6e1h/trace.md` |
| [6TT7-心磷脂R301定位.md](Findings/6TT7/6TT7-心磷脂R301定位.md) | `/storage/penghongen/LigandSeek/ligand_finding_v1/figures/6tt7/trace.md` |
| [5JZC-七拷贝ANP与F600受体占位.md](Findings/5JZC/5JZC-七拷贝ANP与F600受体占位.md) | `/storage/penghongen/LigandSeek/ligand_finding_v1/figures/5jzc/trace.md` |
| [6ZA9-心磷脂与磷脂定位.md](Findings/6ZA9/6ZA9-心磷脂与磷脂定位.md) | `/storage/penghongen/LigandSeek/ligand_finding_v1/figures/6za9/trace.md` |
| [9OTY-v3-首姿与最终修订.md](Findings/9OTY/9OTY-v3-首姿与最终修订.md) | `/storage/penghongen/LigandSeek/ligand_finding_v1/figures/9oty-v3/trace.md` |
| [7X7Y-两个核苷酸口袋.md](Findings/7X7Y/7X7Y-两个核苷酸口袋.md) | `/storage/penghongen/LigandSeek/ligand_finding_v1/figures/7x7y/scientific_analysis/trace.md` |
| [7OCF-独立晶体参照.md](Findings/7OCF/7OCF-独立晶体参照.md) | `/storage/penghongen/LigandSeek/ligand_finding_v1/figures/7ocf/trace.md` |
| [7XDE-核苷酸身份与可见密度.md](Findings/7XDE/7XDE-核苷酸身份与可见密度.md) | `/storage/penghongen/LigandSeek/ligand_finding_v1/figures/7xde/scientific_analysis/trace.md` |
| [7BSP-同图ACP磷酸姿态.md](Findings/7BSP/7BSP-同图ACP磷酸姿态.md) | `/storage/penghongen/LigandSeek/ligand_finding_v1/figures/7bsp/scientific_analysis/figure_code/trace.md` |
| [9OUK-旧中心配体姿态与手性.md](Findings/9OUK/9OUK-旧中心配体姿态与手性.md) | `/storage/penghongen/LigandSeek/ligand_finding_v1/figures/9ouk/trace.md` |
| [7BXU-CLC7核苷酸与脂质样位点.md](Findings/7BXU/7BXU-CLC7核苷酸与脂质样位点.md) | `/storage/penghongen/LigandSeek/ligand_finding_v1/figures/7bxu/scientific_analysis/trace.md` |
| [8WW2-相邻脂质与独立样品羟基.md](Findings/8WW2/8WW2-相邻脂质与独立样品羟基.md) | `/storage/penghongen/LigandSeek/ligand_finding_v1/figures/8ww2/scientific_analysis/trace.md` |
| [6VOH-旧中心匹配与磷酸端.md](Findings/6VOH/6VOH-旧中心匹配与磷酸端.md) | `/storage/penghongen/LigandSeek/ligand_finding_v1/figures/6voh/scientific_analysis/trace.md` |
| [8PQV-公开条目遗失的四个核苷酸.md](Findings/8PQV/8PQV-公开条目遗失的四个核苷酸.md) | `/storage/penghongen/LigandSeek/ligand_finding_v1/figures/8pqv/scientific_analysis/trace.md` |
| [6NPL-胞质核苷酸与膜内磷脂.md](Findings/6NPL/6NPL-胞质核苷酸与膜内磷脂.md) | `/storage/penghongen/LigandSeek/ligand_finding_v1/figures/6npl/scientific_analysis/trace.md` |
| [5WJ9-糖基化位点与孔道对照.md](Findings/5WJ9/5WJ9-糖基化位点与孔道对照.md) | `/storage/penghongen/LigandSeek/ligand_finding_v1/figures/5wj9/trace.md` |
| [6UI9-旧中心草酰乙酸姿态.md](Findings/6UI9/6UI9-旧中心草酰乙酸姿态.md) | `/storage/penghongen/LigandSeek/ligand_finding_v1/figures/6ui9/trace.md` |
| [7OCE-NBQX姿态与独立晶体.md](Findings/7OCE/7OCE-NBQX姿态与独立晶体.md) | `/storage/penghongen/LigandSeek/ligand_finding_v1/figures/7oce/trace.md` |
| [7OCE-NBQX两种受体与独立晶体.md](Findings/7OCE/7OCE-NBQX两种受体与独立晶体.md) | `/storage/penghongen/LigandSeek/ligand_finding_v1/figures/7oce/ca2/trace.md` |
| [7LEP-MPQX两种受体与独立晶体.md](Findings/7LEP/7LEP-MPQX两种受体与独立晶体.md) | `/storage/penghongen/LigandSeek/ligand_finding_v1/figures/7lep/trace.md` |
| [9OUK-整图定位与S型姿态.md](Findings/9OUK/9OUK-整图定位与S型姿态.md) | `/storage/penghongen/LigandSeek/ligand_finding_v1/figures/9ouk-strict/trace.md` |
| [7LRD-DNMDP前五姿态与晶体.md](Findings/7LRD/7LRD-DNMDP前五姿态与晶体.md) | `/storage/penghongen/LigandSeek/ligand_finding_v1/figures/7lrd/trace.md` |
| [6V01-后增PIP2位点与候选预算.md](Findings/6V01/6V01-后增PIP2位点与候选预算.md) | `/storage/penghongen/LigandSeek/ligand_finding_v1/figures/6v01/scientific_analysis/trace.md` |
| [7U6Y-五份后补ATP.md](Findings/7U6Y/7U6Y-五份后补ATP.md) | `/storage/penghongen/LigandSeek/ligand_finding_v1/figures/7u6y/scientific_analysis/trace.md` |
| [9LNO-底物口袋的残余密度.md](Findings/9LNO/9LNO-底物口袋的残余密度.md) | `/storage/penghongen/LigandSeek/ligand_finding_v1/figures/9lno-posthoc/trace.md` |
| [8SUR-Asn785糖基与脂质样密度.md](Findings/8SUR/8SUR-Asn785糖基与脂质样密度.md) | `/storage/penghongen/LigandSeek/ligand_finding_v1/figures/8sur/posthoc_foreground_20261122/trace.md` |
| [9E1T-Asn148糖基与金属环境.md](Findings/9E1T/9E1T-Asn148糖基与金属环境.md) | `/storage/penghongen/LigandSeek/ligand_finding_v1/figures/9e1t/posthoc_foreground_20261122/trace.md` |
| [6VOH-整图定位与ADP替代.md](Findings/6VOH/6VOH-整图定位与ADP替代.md) | `/storage/penghongen/LigandSeek/ligand_finding_v1/figures/6voh/scientific_analysis/strict-comparison/publication/trace.md` |
| [8DAR-Cdc48的ATP与ADP.md](Findings/8DAR/8DAR-Cdc48的ATP与ADP.md) | `/storage/penghongen/LigandSeek/ligand_finding_v1/figures/8dar/scientific_analysis/trace.md` |
| [5JZC-补充原生图-1.md](Findings/5JZC/5JZC-补充原生图-1.md) | `/storage/penghongen/LigandSeek/ligand_finding_v1/figures/5jzc/publication/native-controls-1/trace.md` |
| [5JZC-补充原生图-2.md](Findings/5JZC/5JZC-补充原生图-2.md) | `/storage/penghongen/LigandSeek/ligand_finding_v1/figures/5jzc/publication/native-controls-2/trace.md` |
| [6E1H-补充原生图-1.md](Findings/6E1H/6E1H-补充原生图-1.md) | `/storage/penghongen/LigandSeek/ligand_finding_v1/figures/6e1h/publication/native-controls-1/trace.md` |
| [6FFC-补充原生图-1.md](Findings/6FFC/6FFC-补充原生图-1.md) | `/storage/penghongen/LigandSeek/ligand_finding_v1/figures/6ffc/publication/native-controls-1/trace.md` |
| [6FFC-补充原生图-2.md](Findings/6FFC/6FFC-补充原生图-2.md) | `/storage/penghongen/LigandSeek/ligand_finding_v1/figures/6ffc/publication/native-controls-2/trace.md` |
| [6NPL-补充原生图-1.md](Findings/6NPL/6NPL-补充原生图-1.md) | `/storage/penghongen/LigandSeek/ligand_finding_v1/figures/6npl/publication/native-controls-1/trace.md` |
| [6V01-补充原生图-1.md](Findings/6V01/6V01-补充原生图-1.md) | `/storage/penghongen/LigandSeek/ligand_finding_v1/figures/6v01/publication/native-controls-1/trace.md` |
| [6VOH-补充原生图-1.md](Findings/6VOH/6VOH-补充原生图-1.md) | `/storage/penghongen/LigandSeek/ligand_finding_v1/figures/6voh/publication/native-controls-1/trace.md` |
| [6ZA9-补充原生图-1.md](Findings/6ZA9/6ZA9-补充原生图-1.md) | `/storage/penghongen/LigandSeek/ligand_finding_v1/figures/6za9/publication/native-controls-1/trace.md` |
| [7BXU-补充原生图-1.md](Findings/7BXU/7BXU-补充原生图-1.md) | `/storage/penghongen/LigandSeek/ligand_finding_v1/figures/7bxu/publication/native-controls-1/trace.md` |
| [7LEP-补充原生图-1.md](Findings/7LEP/7LEP-补充原生图-1.md) | `/storage/penghongen/LigandSeek/ligand_finding_v1/figures/7lep/publication/native-controls-1/trace.md` |
| [7LRD-补充原生图-1.md](Findings/7LRD/7LRD-补充原生图-1.md) | `/storage/penghongen/LigandSeek/ligand_finding_v1/figures/7lrd/publication/native-controls-1/trace.md` |
| [7OCE-补充原生图-1.md](Findings/7OCE/7OCE-补充原生图-1.md) | `/storage/penghongen/LigandSeek/ligand_finding_v1/figures/7oce/publication/native-controls-1/trace.md` |
| [7X7Y-补充原生图-1.md](Findings/7X7Y/7X7Y-补充原生图-1.md) | `/storage/penghongen/LigandSeek/ligand_finding_v1/figures/7x7y/publication/native-controls-1/trace.md` |
| [8PQV-补充原生图-1.md](Findings/8PQV/8PQV-补充原生图-1.md) | `/storage/penghongen/LigandSeek/ligand_finding_v1/figures/8pqv/publication/native-controls-1/trace.md` |
| [6AYF-文献口袋与整图盲检.md](Findings/6AYF/6AYF-文献口袋与整图盲检.md) | `/storage/penghongen/LigandSeek/ligand_finding_v1/figures/6ayf/trace.md` |
| [6BO8-文献口袋与整图盲检.md](Findings/6BO8/6BO8-文献口袋与整图盲检.md) | `/storage/penghongen/LigandSeek/ligand_finding_v1/figures/6bo8/trace.md` |
| [8X2K-两种受体与脂质头基.md](Findings/8X2K/8X2K-两种受体与脂质头基.md) | `/storage/penghongen/LigandSeek/ligand_finding_v1/figures/8x2k/strict_gt_ca2_headgroup_20261122/trace.md` |
| [8X2K-油酰乙醇胺与实测构象.md](Findings/8X2K/8X2K-油酰乙醇胺与实测构象.md) | `/storage/penghongen/LigandSeek/ligand_finding_v1/figures/8x2k/strict_gt_headgroup_20261122/trace.md` |
| [7S88-文献口袋与整图盲检.md](Findings/7S88/7S88-文献口袋与整图盲检.md) | `/storage/penghongen/LigandSeek/ligand_finding_v1/figures/7s88/trace.md` |
| [9OUL-旧中心与配对区域的条件姿态.md](Findings/9OUL/9OUL-旧中心与配对区域的条件姿态.md) | `/storage/penghongen/LigandSeek/ligand_finding_v1/figures/9oul-relaxed/trace.md` |
| [7BSP-旧中心ACP末端磷酸与同图重拟合.md](Findings/7BSP/7BSP-旧中心ACP末端磷酸与同图重拟合.md) | `/storage/penghongen/LigandSeek/ligand_finding_v1/figures/7bsp-oldcenter/trace.md` |
| [6NR2-整图与旧中心的33原子比较.md](Findings/6NR2/6NR2-整图与旧中心的33原子比较.md) | `/storage/penghongen/LigandSeek/ligand_finding_v1/figures/6nr2/scientific_analysis/publication/all-conditions/trace.md` |
| [8FLM-中央与两级外侧.md](Findings/8FLM/8FLM-中央与两级外侧.md) | `/storage/penghongen/LigandSeek/ligand_finding_v1/figures/8flm/strict_registered_and_posthoc_20261122/trace.md` |
| [8FLM-CryoAtom2事后检出的远端重复界面.md](Findings/8FLM/8FLM-CryoAtom2事后检出的远端重复界面.md) | `/storage/penghongen/LigandSeek/ligand_finding_v1/figures/8flm/strict_registered_and_posthoc_20261122/publication/posthoc/trace.md` |
| [7U6Y-E1601五十姿态中的第29名.md](Findings/7U6Y/7U6Y-E1601五十姿态中的第29名.md) | `/storage/penghongen/LigandSeek/ligand_finding_v1/figures/7u6y/scientific_analysis/publication/rank29/trace.md` |
| [5JZC-find-build-ca2-补充.md](Findings/5JZC/5JZC-find-build-ca2-补充.md) | `/storage/penghongen/LigandSeek/ligand_finding_v1/supplement_20261122/figures/5jzc/find-build/ca2/trace.md` |
| [6FFC-find-build-ca2-补充.md](Findings/6FFC/6FFC-find-build-ca2-补充.md) | `/storage/penghongen/LigandSeek/ligand_finding_v1/supplement_20261122/figures/6ffc/find-build/ca2/trace.md` |
| [6VOH-find-match-build-ca2-科学来源.md](Findings/6VOH/6VOH-find-match-build-ca2-科学来源.md) | `/storage/penghongen/LigandSeek/ligand_finding_v1/supplement_20261122/match/figures/6VOH-find-match-build-ca2/trace.md` |
| [6VOH-match-build-union-gt-科学来源.md](Findings/6VOH/6VOH-match-build-union-gt-科学来源.md) | `/storage/penghongen/LigandSeek/ligand_finding_v1/supplement_20261122/match/figures/6VOH-match-build-union-gt/trace.md` |
| [7WDB-match-build-pair-gt-科学来源.md](Findings/7WDB/7WDB-match-build-pair-gt-科学来源.md) | `/storage/penghongen/LigandSeek/ligand_finding_v1/supplement_20261122/match/figures/7WDB-match-build-pair-gt/trace.md` |
| [7WDB-match-build-union-gt-科学来源.md](Findings/7WDB/7WDB-match-build-union-gt-科学来源.md) | `/storage/penghongen/LigandSeek/ligand_finding_v1/supplement_20261122/match/figures/7WDB-match-build-union-gt/trace.md` |
| [7XDE-find-match-build-ca2-科学来源.md](Findings/7XDE/7XDE-find-match-build-ca2-科学来源.md) | `/storage/penghongen/LigandSeek/ligand_finding_v1/supplement_20261122/match/figures/7XDE-find-match-build-ca2/trace.md` |
| [8DAR-find-match-build-ca2-科学来源.md](Findings/8DAR/8DAR-find-match-build-ca2-科学来源.md) | `/storage/penghongen/LigandSeek/ligand_finding_v1/supplement_20261122/match/figures/8DAR-find-match-build-ca2/trace.md` |
| [8DAR-match-build-union-gt-科学来源.md](Findings/8DAR/8DAR-match-build-union-gt-科学来源.md) | `/storage/penghongen/LigandSeek/ligand_finding_v1/supplement_20261122/match/figures/8DAR-match-build-union-gt/trace.md` |
| [8PQV-find-build-ca2-补充.md](Findings/8PQV/8PQV-find-build-ca2-补充.md) | `/storage/penghongen/LigandSeek/ligand_finding_v1/supplement_20261122/figures/8pqv/find-build/ca2/trace.md` |
| [8XO9-build-only-gt-补充.md](Findings/8XO9/8XO9-build-only-gt-补充.md) | `/storage/penghongen/LigandSeek/ligand_finding_v1/supplement_20261122/figures/8xo9/build-only/gt/trace.md` |
| [8XXV-find-build-ca2-补充.md](Findings/8XXV/8XXV-find-build-ca2-补充.md) | `/storage/penghongen/LigandSeek/ligand_finding_v1/supplement_20261122/figures/8xxv/find-build/ca2/trace.md` |
| [8YYX-find-build-ca2-补充.md](Findings/8YYX/8YYX-find-build-ca2-补充.md) | `/storage/penghongen/LigandSeek/ligand_finding_v1/supplement_20261122/figures/8yyx/find-build/ca2/trace.md` |
| [9E1T-find-match-build-ca2-科学来源.md](Findings/9E1T/9E1T-find-match-build-ca2-科学来源.md) | `/storage/penghongen/LigandSeek/ligand_finding_v1/supplement_20261122/match/figures/9E1T-find-match-build-ca2/trace.md` |
| [9IYB-find-build-ca2-补充.md](Findings/9IYB/9IYB-find-build-ca2-补充.md) | `/storage/penghongen/LigandSeek/ligand_finding_v1/supplement_20261122/figures/9iyb/find-build/ca2/trace.md` |
| [9LK8-build-only-gt-补充.md](Findings/9LK8/9LK8-build-only-gt-补充.md) | `/storage/penghongen/LigandSeek/ligand_finding_v1/supplement_20261122/figures/9lk8/build-only/gt/trace.md` |
| [9LK8-find-build-ca2-补充.md](Findings/9LK8/9LK8-find-build-ca2-补充.md) | `/storage/penghongen/LigandSeek/ligand_finding_v1/supplement_20261122/figures/9lk8/find-build/ca2/trace.md` |
| [9LNM-match-build-union-gt-科学来源.md](Findings/9LNM/9LNM-match-build-union-gt-科学来源.md) | `/storage/penghongen/LigandSeek/ligand_finding_v1/supplement_20261122/match/figures/9LNM-match-build-union-gt/trace.md` |
| [9LNO-match-build-union-gt-科学来源.md](Findings/9LNO/9LNO-match-build-union-gt-科学来源.md) | `/storage/penghongen/LigandSeek/ligand_finding_v1/supplement_20261122/match/figures/9LNO-match-build-union-gt/trace.md` |
| [历史配体简图-5JZC.md](Findings/5JZC/历史配体简图-5JZC.md) | `/storage/penghongen/LigandSeek/ligand_finding_v1/supplement_20261122/figures/history_panels/5jzc/trace.md` |
| [历史配体简图-6E1H.md](Findings/6E1H/历史配体简图-6E1H.md) | `/storage/penghongen/LigandSeek/ligand_finding_v1/supplement_20261122/figures/history_panels/6e1h/trace.md` |
| [历史配体简图-6FFC.md](Findings/6FFC/历史配体简图-6FFC.md) | `/storage/penghongen/LigandSeek/ligand_finding_v1/supplement_20261122/figures/history_panels/6ffc/trace.md` |
| [历史配体简图-6TT7.md](Findings/6TT7/历史配体简图-6TT7.md) | `/storage/penghongen/LigandSeek/ligand_finding_v1/supplement_20261122/figures/history_panels/6tt7/trace.md` |
| [6UI9-历史配体简图.md](Findings/6UI9/6UI9-历史配体简图.md) | `/storage/penghongen/LigandSeek/ligand_finding_v1/supplement_20261122/figures/history_panels/6ui9/trace.md` |
| [历史配体简图-6V01.md](Findings/6V01/历史配体简图-6V01.md) | `/storage/penghongen/LigandSeek/ligand_finding_v1/supplement_20261122/figures/history_panels/6v01/trace.md` |
| [历史配体简图-6ZA9.md](Findings/6ZA9/历史配体简图-6ZA9.md) | `/storage/penghongen/LigandSeek/ligand_finding_v1/supplement_20261122/figures/history_panels/6za9/trace.md` |
| [7LEP-历史配体简图.md](Findings/7LEP/7LEP-历史配体简图.md) | `/storage/penghongen/LigandSeek/ligand_finding_v1/supplement_20261122/figures/history_panels/7lep/trace.md` |
| [7LRD-历史配体简图.md](Findings/7LRD/7LRD-历史配体简图.md) | `/storage/penghongen/LigandSeek/ligand_finding_v1/supplement_20261122/figures/history_panels/7lrd/trace.md` |
| [7OCE-历史配体简图.md](Findings/7OCE/7OCE-历史配体简图.md) | `/storage/penghongen/LigandSeek/ligand_finding_v1/supplement_20261122/figures/history_panels/7oce/trace.md` |
| [7OCF-历史配体简图.md](Findings/7OCF/7OCF-历史配体简图.md) | `/storage/penghongen/LigandSeek/ligand_finding_v1/supplement_20261122/figures/history_panels/7ocf/trace.md` |
| [历史配体简图-7U6Y.md](Findings/7U6Y/历史配体简图-7U6Y.md) | `/storage/penghongen/LigandSeek/ligand_finding_v1/supplement_20261122/figures/history_panels/7u6y/trace.md` |
| [7WDB-历史配体简图.md](Findings/7WDB/7WDB-历史配体简图.md) | `/storage/penghongen/LigandSeek/ligand_finding_v1/supplement_20261122/figures/history_panels/7wdb/trace.md` |
| [历史配体简图-8PQV.md](Findings/8PQV/历史配体简图-8PQV.md) | `/storage/penghongen/LigandSeek/ligand_finding_v1/supplement_20261122/figures/history_panels/8pqv/trace.md` |
| [8WJX-历史配体简图.md](Findings/8WJX/8WJX-历史配体简图.md) | `/storage/penghongen/LigandSeek/ligand_finding_v1/supplement_20261122/figures/history_panels/8wjx/trace.md` |
| [历史配体简图-8XXV.md](Findings/8XXV/历史配体简图-8XXV.md) | `/storage/penghongen/LigandSeek/ligand_finding_v1/supplement_20261122/figures/history_panels/8xxv/trace.md` |
| [历史配体简图-8YYX.md](Findings/8YYX/历史配体简图-8YYX.md) | `/storage/penghongen/LigandSeek/ligand_finding_v1/supplement_20261122/figures/history_panels/8yyx/trace.md` |
| [9E1T-历史配体简图.md](Findings/9E1T/9E1T-历史配体简图.md) | `/storage/penghongen/LigandSeek/ligand_finding_v1/supplement_20261122/figures/history_panels/9e1t/trace.md` |
| [历史配体简图-9IYB.md](Findings/9IYB/历史配体简图-9IYB.md) | `/storage/penghongen/LigandSeek/ligand_finding_v1/supplement_20261122/figures/history_panels/9iyb/trace.md` |
| [9LK8-历史配体简图.md](Findings/9LK8/9LK8-历史配体简图.md) | `/storage/penghongen/LigandSeek/ligand_finding_v1/supplement_20261122/figures/history_panels/9lk8/trace.md` |
| [9LNM-历史配体简图.md](Findings/9LNM/9LNM-历史配体简图.md) | `/storage/penghongen/LigandSeek/ligand_finding_v1/supplement_20261122/figures/history_panels/9lnm/trace.md` |
| [9LNO-历史配体简图.md](Findings/9LNO/9LNO-历史配体简图.md) | `/storage/penghongen/LigandSeek/ligand_finding_v1/supplement_20261122/figures/history_panels/9lno/trace.md` |
| [9OTY-历史配体简图.md](Findings/9OTY/9OTY-历史配体简图.md) | `/storage/penghongen/LigandSeek/ligand_finding_v1/supplement_20261122/figures/history_panels/9oty/trace.md` |
| [9OUK-历史配体简图.md](Findings/9OUK/9OUK-历史配体简图.md) | `/storage/penghongen/LigandSeek/ligand_finding_v1/supplement_20261122/figures/history_panels/9ouk/trace.md` |
| [9OUL-历史配体简图.md](Findings/9OUL/9OUL-历史配体简图.md) | `/storage/penghongen/LigandSeek/ligand_finding_v1/supplement_20261122/figures/history_panels/9oul/trace.md` |
| [9U9V-历史配体简图.md](Findings/9U9V/9U9V-历史配体简图.md) | `/storage/penghongen/LigandSeek/ligand_finding_v1/supplement_20261122/figures/history_panels/9u9v/trace.md` |
| [6NF4-界面密度的科学说明.md](Findings/6NF4/6NF4-界面密度的科学说明.md) | `/storage/penghongen/LigandSeek/ligand_finding_v1/figures/6nf4/scientific_analysis/科学分析.md` |

</details>

每份说明保留实验发生时写下的原文。进入当前图页、打开可编辑会话或重建图片，请使用正式 PPT 中的图名批注。受控 E2E 与实际全身份实验分别沿用各自的原始评价。
