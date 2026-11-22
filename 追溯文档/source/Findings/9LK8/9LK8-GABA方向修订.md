# 9LK8 的 GABA 方向与受体条件

人源 GAT3 的早、晚模型在同一处建入 7 个重原子的 γ-氨基丁酸（GABA，CCD 为 ABU）。GT 首选比旧版更接近修订坐标，CA2 首选将氨基端的指向反转。CA2 排名第 3 的真实姿态恢复了较接近修订值的方向。

## 真实输入、运行与配体定位

实验根为 `/storage/penghongen/LigandSeek/ligand_finding_v1`，其下 `inputs/9lk8/` 的 `old.cif`、`reference.cif`、`experiment.map.gz` 分别保存早版、晚版坐标及正式输入地图，`sites.json` 和 `provenance.json` 给出位点、来源与校验摘要。旧、新坐标版本为 v1.1 和 v2.0，作者链 A 的 701 位均为 ABU，label asym ID 均为 B。实验图为 EMD-63171，分辨率 3.4 Å，输入解压后的完整 MRC 的 SHA-256 为 `498fce804e42accb1bc12f797be0bd8e6086c5ceaf6789646b6a644d5fe8f69f`。

在服务器冻结的 LigandSeek release 根目录使用正式运行命令。

```bash
bash Findings/cases/9lk8/strict.sh
```

冻结代码为 `d67b5725273d6c190077bedb72b3579d382ffcc2`，对应收据为实验根下 `submitted-487455-pWxhzR2U/formal-commands.sh`。

| 条件 | 本次运行的真实受体（相对实验根） | 含原始预测、评价和具名 sites.json 的结果目录（相对实验根） |
| --- | --- | --- |
| GT | `experiments/9lk8/strict/gt/attempts/487455-dPD3VYdm/prepared/receptor.cif` | `experiments/9lk8/strict/gt/attempts/487455-dPD3VYdm/` |
| CA2 | `experiments/9lk8/strict/ca2/attempts/487455-CIfYb3EZ/prepared/receptor.cif` | `experiments/9lk8/strict/ca2/attempts/487455-CIfYb3EZ/` |

两个受体条件都在 100% 预算内从全图第 1 个考察区域自行定位至实例 0，均通过最终前景选择。GT 候选区域覆盖／实例覆盖为 64.21%／73.49%，CA2 为 64.04%／87.95%。两次仅给定一种候选身份，因此测量支持定位与姿态比较。

名次取自各实际结果目录 `predictions/build/0/ranking.json` 的 `self_ranking`。采样号通过同目录 `candidates.json` 连接 `poses.sdf` 的分子记录，按原始记录字节提取。用 `evaluation/build.json` 核对自排序名次、从零计数的 SDF 记录和 RMSD，按 `reference_geometry.npz` 中的实际原子名与坐标比较。所有距离均保留原地图的世界坐标，不另行拟合。

## 哪一端更接近修订模型

方向量取由 γ-氨基氮 N 指向羧基碳 C 的向量，与修订坐标同一向量取夹角。羧酸端由 C、O、OXT 三个重原子组成，两个羧酸氧取对称等价的最小距离。氨基端由 N、CD 两个重原子组成。各分组使用使整分子 RMSD 最小的同一原子对应。ABU 没有立体碳中心。

| 姿态 | 排名 | 采样号／SDF 记录 | 全配体 RMSD（Å） | 方向误差 | 羧酸端 RMSD（Å） | 氨基氮距离（Å） |
| --- | ---: | --- | ---: | ---: | ---: | ---: |
| 早版 | — | — | 2.071 | 37.4° | 2.687 | 1.100 |
| GT 首选 | 1 | 20/20 | 1.274 | 14.8° | 1.339 | 1.145 |
| GT 前五最近 | 2 | 22/22 | 1.225 | 9.9° | 1.303 | 0.831 |
| CA2 首选 | 1 | 30/30 | 3.951 | 146.7° | 4.552 | 5.197 |
| CA2 前五最近 | 3 | 20/20 | 1.313 | 23.9° | 0.946 | 1.896 |

GT 首选羧酸端误差下降，氨基氮仍比旧版高 0.045 Å。CA2 首选的两个末端朝向近乎颠倒，前五中第 3 名显著恢复。两个受体条件下，前五中最近者均需借助晚版参考才能选出。2026-01-01 的主图快照与当前图解压后完整字节一致。在作者等值 0.186 下，早版的 7 个原子均达到阈值；晚版羧基氧 O 处原始密度仅 0.064。图中展示的是相对修订坐标的改进。[RCSB 9LK8](https://www.rcsb.org/structure/9LK8) · [作者地图等值](https://pdbj.org/emnavi/quick.php?id=63171)

本例属于联合后备页 `@@backup-gaba-noradrenaline-pose-revisions`。论文图代码及收据位于 `画图/画图代码/BACKUP/small-pose-revisions/9lk8/`，初始会话、最终会话与逐视角操作位于 `画图/Chimera/BACKUP/9LK8/`。服务器同文说明位于 `/storage/penghongen/LigandSeek/ligand_finding_v1/figures/9lk8/trace.md`。
