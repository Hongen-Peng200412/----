# 7EJX X 类运行前假说

GPR88 加药样品胞外口袋仍有可疑密度，2-PCCA 已知位点在胞内。 本实验从整图自动定位。对相同候选集合先运行早版去配体受体（GT），再运行 CryoAtom2 受体（CA2），两套条件各自生成模拟密度。

## 当前结果与产物

|受体|状态|指标与图|
|---|---|---|
|GT|完成|自动选中胞外候选 blob 0，文献标记距中心 6.89 Å。两独立主图支持同一处信号。|
|CA2|完成|自动选中胞外候选 blob 0，文献标记距中心 6.64 Å。化学归属仍为候选解释。|

服务器原件位于 `/storage/penghongen/LigandSeek/ligand_finding_v1/inputs/7ejx/`，`provenance.json` 保存来源。每次实验位于 `/storage/penghongen/LigandSeek/ligand_finding_v1/experiments/7ejx/strict/{gt,ca2}/`。各条件下的 `prepared/` 保存实际受体和同网格密度，`predictions/` 保存预测，`evaluation/` 保存独立参考下的指标。条件目录的 `sites.json` 保存本例每个具名位点的覆盖、预算、所有配对区域及姿态证据，由同一正式入口调用 `Findings/assess.py` 生成。实际日志在该条件的 `attempts/`。本实验沿用模型原输出，不创建 W&B 训练运行。

本条件允许对接全部按标准规则获选的区域；结果另按 100%、200%、300% 预算及前一、前五姿态报告。

[与无药样品的同一口袋比较](../7wz4/GPR88胞外密度复核.md)在已建蛋白之外发现重复高密度信号。两种受体条件都自动选中该区域。既有的胞内 J5F 与该胞外信号空间分离。首选脂肪酸构象在双键处偏向反式，不能确认顺式油酸。

[GT 逐实例原始结果](results/strict/gt.json) · [CA2 逐实例原始结果](results/strict/ca2.json)。两份本地 JSON 均与服务器正式结果的 SHA-256 一致。

[该病例的论文页、初始与逐图 ChimeraX 会话、原生命令及原件追溯](../../visualization/gpr88/README.md)。

<!-- case-evidence-links -->
[事后区域与对照](事后筛查与既有胞外口袋.md)
<!-- case-evidence-links-end -->

## 正式运行命令

```bash
bash Findings/cases/7ejx/strict.sh
```

## 核查命令与历次尝试

2026-11-21 02:17（北京时间）提交分配 487455。固定代码 0c0c24de9a6cb884d554878c6e22b416b0cda4a6，服务器提交收据为 /storage/penghongen/LigandSeek/ligand_finding_v1/submitted-487455-zJa9FE6x/formal-commands.sh。门控分别核对归档 SHA-256、bash -n、两个入口的 --help、模型目录及解释器可执行权限。分配状态使用 squeue 查询。

2026-11-21 02:43，487455 接收冻结版本 7ec10856 的同一病例正式命令。收据为 `/storage/penghongen/LigandSeek/ligand_finding_v1/submitted-487455-bTaB2w4r/formal-commands.sh`。9E1T 将从已完成的通用评估发布具名指标，其余三例复用各自已完成的 Prepare 重试 Infer。旧版失败原因及日志保留在各 `attempts`。

### 早期受体条件的实际尝试目录

服务器保留了以下早期尝试的控制台记录。这些目录未发布最终采用的 `sites.json`，正式结果已在本日志前半部分列出。

|受体|先前尝试及控制台|可核实的记录|
|---|---|---|
|GT|`/storage/penghongen/LigandSeek/ligand_finding_v1/experiments/7ejx/strict/gt/attempts/487455-F3iRvglP/console.log`|旧版 Bash 入口展开空的 `limit` 数组时退出。|
|CA2|`/storage/penghongen/LigandSeek/ligand_finding_v1/experiments/7ejx/strict/ca2/attempts/487455-0VLbkIYP/console.log`|旧版 Bash 入口展开空的 `limit` 数组时退出。|
