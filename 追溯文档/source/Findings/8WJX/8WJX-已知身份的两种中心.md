# 8WJX 的 ADP R601 在两个输入中心下的宽松建模

本例在两种实际输入受体下分别执行两种已知身份的任务。Build-only 给定早版该配体所有可见重原子的世界质心。Find+Build 独立运行 Find，按完整考察顺序选取预算内且与修订实例双向覆盖均达到 0.30 的第一个区域，再取该区域的预测中心。两种任务都直接给定 ADP 的非立体模型 SMILES `Nc1ncnc2c1ncn2C1OC(COP(=O)(O)OP(=O)(O)O)C(O)C1O`。身份选择、晚版参考以及该位点的化学身份均已知；Find+Build 用晚版实例与预测区域的配对进行选区。GT 指早版去配体受体，CA2 指 CryoAtom2 预测受体。

## 服务器输入与正式命令

实验根 `/storage/penghongen/LigandSeek/ligand_finding_v1` 下的 `inputs/8wjx/` 保存真实实验图、早版和修订坐标、具名位点及来源。`prepared/gt/sample.json` 和 `prepared/ca2/sample.json` 指定宽松实验实际输入的受体。地图与两版位置背景见[严格病例科学说明](8WJX-ADP姿态修订.md)。宽松预测、定位区域、SDF、排名与中心均来自下表宽松尝试自己的目录。

正式运行命令分属两个独立实验，由服务器冻结的 LigandSeek release 根分别执行。

```bash
bash Findings/cases/8wjx/build-only.sh
```

```bash
bash Findings/cases/8wjx/find-build.sh
```

提交收据为 `/storage/penghongen/LigandSeek/ligand_finding_v1/submitted-489825-gnfyAksL/formal-commands.sh`，科学 release 为 `d67b5725273d6c190077bedb72b3579d382ffcc2`。每个具名任务的 `experiments/8wjx/<任务>/<受体>/result.json` 指向本次成功的 `work_directory` 与 `poses.json`。下表给出该目录相对服务器实验根的地址。

| 实验条件 | 真实工作目录 | 实际输入中心 XYZ（Å） | 距旧中心（Å） | 区域覆盖／实例覆盖 |
| --- | --- | --- | ---: | --- |
| 旧中心，GT | `experiments/8wjx/build-only/gt/attempts/489825-WfGlp6vC` | (124.3999, 121.9573, 89.3744) | 0.000 | 给定旧中心 |
| Find 中心，GT | `experiments/8wjx/find-build/gt/attempts/489825-1zByF156` | (124.4841, 122.0202, 89.3746) | 0.105 | 69.45%／90.94% |
| 旧中心，CA2 | `experiments/8wjx/build-only/ca2/attempts/489825-7y9dg4mY` | (124.3999, 121.9573, 89.3744) | 0.000 | 给定旧中心 |
| Find 中心，CA2 | `experiments/8wjx/find-build/ca2/attempts/489825-mWo3pyr4` | (124.5689, 122.1527, 89.4970) | 0.286 | 70.06%／88.30% |

两个 Find 条件都选中区域 0，对应修订实例 0、全图第一考察区域。取 `result.json`、`selection.json`、`poses.json` 连接到该实例，再用 `predictions/build/0/scientific_input.json` 核实 Build 实收的中心和身份。每个工作目录独立保留 `predictions/build/0/poses.sdf`、`ranking.json` 与 `candidates.json`。以 `self_ranking` 自排序名次连接到采样号和从零起算的 SDF 记录；用 `poses.json.requests[].poses` 核验名次、采样和独立 RMSD。所有位置均使用地图绝对坐标，无刚体拟合。

## 实际姿态、排名与宽松结果

早版相对修订坐标的 27 个可见重原子对称 RMSD 为 2.032 Å。磷酸组包含两个磷与六个氧，α 和 β 非桥氧分别允许对称交换。原子顺序在计算前按 CCD 键图核对。

| 条件 | 选择 | 模型名次 | 采样号／SDF 记录 | 全体 RMSD（Å） | 二磷酸／核糖／腺嘌呤 RMSD（Å） | PA／PB 同名距离（Å） |
| --- | --- | ---: | --- | ---: | --- | --- |
| 旧中心，GT | 首选 | 1 | 2／2 | 0.974 | 1.257／0.901／0.752 | 1.088／0.783 |
| 旧中心，GT | 前五中距晚版最近 | 4 | 47／47 | 0.746 | 1.006／0.762／0.412 | 0.950／0.706 |
| Find 中心，GT | 首选 | 1 | 2／2 | 0.983 | 1.303／0.880／0.744 | 1.043／0.745 |
| Find 中心，GT | 前五中距晚版最近 | 2 | 47／47 | 0.707 | 0.962／0.712／0.393 | 0.901／0.684 |
| 旧中心，CA2 | 首选 | 1 | 2／2 | 0.994 | 1.364／0.811／0.768 | 1.086／0.632 |
| 旧中心，CA2 | 前五中距晚版最近 | 4 | 11／11 | 0.646 | 0.842／0.682／0.376 | 0.859／0.504 |
| Find 中心，CA2 | 首选 | 1 | 2／2 | 1.011 | 1.324／0.762／0.913 | 1.025／0.582 |
| Find 中心，CA2 | 前五中距晚版最近 | 5 | 11／11 | 0.631 | 0.798／0.648／0.434 | 0.818／0.477 |

四份首选在二磷酸端距修订坐标 1.257–1.364 Å，早版为 3.513 Å。八份宽松 SDF 均保留 CCD 的四个核糖碳中心。显式 P=O 键图下的 PA 形式立体标记依赖非桥氧的表示；本例比较磷端位置。原图与 2025-01-01 快照的解压 MRC 字节相同，图中以作者等值 0.238 展示。同图的磷中心不足以独立判定化学连接顺序。

## 与严格输出的逐坐标对照

从宽松和严格两份相互独立的 SDF 中取同一受体、同一 SDF 记录号，核对原记录的每一字节，并按同一份原子顺序逐一比较世界坐标。下表为每个宽松姿态相对严格文件中同记录号的结果。严格 SDF 只用于此项复核，每张图实际载入的都是宽松尝试的 SDF。

| 条件 | 首选原字节相同／最大单原子差（Å） | 前五最近原字节相同／最大单原子差（Å） |
| --- | --- | --- |
| 旧中心，GT | 否／0.28599 | 否／0.07850 |
| Find 中心，GT | 是／0.00000 | 是／0.00000 |
| 旧中心，CA2 | 否／0.39017 | 否／0.31156 |
| Find 中心，CA2 | 否／0.00010 | 否／0.01124 |

此联合页的图集稳定名为 `@@backup-known-identity-build-centers`。论文目录 `画图/画图代码/BACKUP/relaxed-pose-centers/8wjx/` 保存本病例真实原件路径和科学收据，`画图/Chimera/BACKUP/8WJX-relaxed/` 保存本病例专用初始与四份最终 CXS、PNG 和原生教程。服务器同文说明为 `/storage/penghongen/LigandSeek/ligand_finding_v1/figures/8wjx-relaxed/trace.md`。
