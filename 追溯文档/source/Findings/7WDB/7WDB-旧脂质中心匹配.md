# 7WDB 中已知旧中心的脂质匹配

7WDB 是人源 TRPC5 同源四聚体，EMD-32436 的报告分辨率为 2.40 Å。v1.2 到 v2.0 的修订将作者链 A、B、C、D 的 907 位从甘油二酯 7OC 改为 A1L8M。已知位点实验向模型提供旧版各链可见重原子的质心。六候选和两候选为独立运行。四个链位点属于同一四聚体和同一张图。[7WDB 修订历史](https://www.rcsb.org/versions/7WDB) · [EMD-32436 元数据](https://www.ebi.ac.uk/emdb/api/entry/map/32436)

## 修订坐标及实验输入

服务器根 `/storage/penghongen/LigandSeek/ligand_finding_v1` 中，`inputs/7wdb/provenance.json` 记录旧版与新版 CIF 的 SHA-256，分别是 `ce5c14a3f490b3bf0451f566084f04941b121181281502bb05e06fc4dd4ec55e`、`ef0e6c011f03e644fbfcd9d750c775e9f3939a06647a82d1f51e9142b571a2e7`。当前主图和修订前 2025-01-01 的公开快照解压后全部 MRC 字节相同，SHA-256 为 `c1576a1e9724fdbe8366f9bfc0d692b706ee2d048ee176c4381a2f10fcadb9ad`。四链旧位点的 37 个重原子质心见 `inputs/7wdb/sites.json`。A 链的实际查询中心为 (145.039703, 164.886973, 166.648703) Å。

每一链两版实建的 37 个重原子在元素、原子名与世界坐标上逐一相同。7OC 字典计 44 个重原子，早版缺少 C25–C28、C46–C48 七个尾部碳；A1L8M 的 37 个重原子均见于修订坐标。两版改变了这组坐标之间的化学连接。甘油部分，旧字典中 C1 连 C2、C3 和 O3P；新字典中 C2 连 C1、C3 和 O2，在密度中的碳坐标仍相同。按 A 链原坐标，旧版 C1–C3 长 2.450 Å，新版 C2–C3 长 1.509 Å。其他三条链分别为 2.450–2.451 Å 和 1.509–1.510 Å。旧侧链长度、双键位置与新版也不同。[7OC](https://www.rcsb.org/ligand/7OC) · [A1L8M](https://www.rcsb.org/ligand/A1L8M)

A 链极性端所选 12 个重原子的原图密度来自三线性插值；在作者推荐的 0.02 等值面上，12 个原子中心均高于该值。C1、C2、C3 中心分别为 0.04644、0.05312、0.04989。两版实建坐标相同，原图密度值也相同。画面支持极性端的局部位置，旧版异常长键及修订后正常的单键长度支持新版甘油连法。该局部比较无法单独鉴定完整尾链或立体构型。

## 正式运行及原始得分

正式作业 489825，发行版本 `d67b5725273d6c190077bedb72b3579d382ffcc2`，提交收据 `submitted-489825-gnfyAksL/formal-commands.sh`。模型为 Matcher 发行 `Matcher_f067782cadf7` 的已知位点程序 `test_真实场景(Structure)/known_site/predict_matcher.py`，权重 `/storage/penghongen/Matcher/runs/density_only-106/train_density_only106_job386151_20260920T230728/BEST.pt`。以下是两个各自独立的正式命令。

```bash
bash Findings/cases/7wdb/match-only-union.sh
bash Findings/cases/7wdb/match-only-pair.sh
```

六候选顺序是 657、7OC、A1L8M、POV、PTY、Y01，两候选仅有 7OC 和 A1L8M。每个任务、受体组合的 `experiments/7wdb/<任务>/<受体>/result.json` 指向实际尝试。尝试中的 `known_site/nxu/queries.jsonl` 保存旧中心与空目标身份，`density_only-106/nxu/7wdb/0.json` 到 `3.json` 保存各链原始前向分数和实际获评的 SMILES。以下单元格为新版 A1L8M 减旧版 7OC 的原始 logit；仅在高于所有其余候选时才计新版独占首位。

|作者链 907 位|六候选 GT|六候选 CA2|两候选 GT|两候选 CA2|
|---|---:|---:|---:|---:|
|A|+0.125|0（并列）|+0.1875|+0.0625|
|B|−0.328125|−0.25|−0.28125|−0.15625|
|C|−0.625|−0.625|−0.53125|−0.53125|
|D|−0.65625|−0.65625|−0.59375|−0.625|


|条件|实际 attempts 子目录|受体 CIF SHA-256|
|---|---|---|
|union-gt|`489825-vCpBFjhL`|`b5d5e7d32158bfe6b743c627f2584a9bbbc801a0ea3f88a23b1ceb854ff19868`|
|union-ca2|`489825-lNaAOd5e`|`2579f9ee88ba19613f700b615849cb8a26f4add78ee7cd3ff0a7bcc5dc9846bd`|
|pair-gt|`489825-nj8jytDD`|`b5d5e7d32158bfe6b743c627f2584a9bbbc801a0ea3f88a23b1ceb854ff19868`|
|pair-ca2|`489825-1Ki61dQ1`|`fafc5d64272bad2b61020040efc95709d9569e20be059f5a52e8e0e8487989d8`|

A 链六候选 GT 的旧、新得分为 8.375、8.5；CA2 为 9.0625、9.0625，并列最高。A 链两候选 GT 为 9.375、9.5625，CA2 为 10.125、10.1875。在 B、C、D 链，六选时都由第三种脂质 PTY 独占最高，二选时均由旧 7OC 领先。两种候选集合的 GT 受体相同，CA2 则为两个实际独立准备的受体，六候选 22,826 个原子，二候选 22,848 个原子。两套 CA2 的分差变化不能直接归于集合大小。原始模型 SMILES 已移除立体标记，各项结果只支持给定候选的连接图排名。

严格版从整图自主定位，在 GT/CA2 及两套候选条件下，对上述四个 907 位均没有满足双向覆盖至少 30% 的区域。严格结果分别在 `experiments/7wdb/{strict,strict-pair}/{gt,ca2}/sites.json`；本页的正分属于已给定中心的 Match-only 实验。稳定图名为 `@@backup-7wdb-known-site-lipid-matching`，论文仓库逐图目录为 `画图/画图代码/BACKUP/7WDB/`，服务器同文为 `/storage/penghongen/LigandSeek/ligand_finding_v1/figures/7wdb/trace.md`。

