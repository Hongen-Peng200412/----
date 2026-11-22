# 9IYB 中补建的前列腺素 D₂ 与实测构型

PDB 9IYB 与 8XXV 同出 Xu 等的 DP2 受体研究。两者有独立的实验图，9IYB 的配体为前列腺素 D₂（CCD 编号 PG2），8XXV 的配体为吲哚美辛。9IYB 的 EMD-60994 分辨率为 2.82 Å；v1.0 坐标缺少 PG2，v2.0 在作者 A 链残基 402（label asym G）建入该分子。[原始论文](https://doi.org/10.1073/pnas.2403304121) · [9IYB 版本历史](https://www.rcsb.org/versions/9IYB) · [EMDB 原图元数据](https://www.ebi.ac.uk/emdb/api/entry/map/60994)

## 原图、真实输入与命令

服务器根为 `/storage/penghongen/LigandSeek/ligand_finding_v1`。其下 `inputs/9iyb/provenance.json` 记载早、晚 CIF 原件 SHA-256 分别为 `9ecef7d011560783ea89e854dca93880aa16ff6c8a052e2bc7c32c503646f69c` 与 `d64d73840df7cf34ff57330da175b97c075a4a72d89b6deff5c7be4c4379c32f`。2025-01-01 历史快照与当前图解压后的 MRC 全字节 SHA-256 同为 `49b6b55f7605c5f6cd22afaabcde6a35f28026054099c75142b10ef145f52827`。晚版 PG2 重原子 10 Å 范围内有 67 对早晚版同名 A 链 Cα，其原坐标 RMSD 为 0.000 Å。地图含 256³ 个体素，步长 0.73 Å；作者建议等值面为 0.30，三线性插值显示 25 个晚版重原子中心中 15 个达到该值。

正式推理作业为 487453，提交版本 `d67b5725273d6c190077bedb72b3579d382ffcc2`，正式命令收据在根下 `submitted-487453-3Uy5Ckwh/formal-commands.sh`。模型来自 `/storage/penghongen/LigandSeek/prepare_release_v1/models`。Find 种子为 0，Build 基础种子为 43200000。正式运行命令如下。

```bash
bash Findings/cases/9iyb/strict.sh
```

GT 是真实早版去配体受体，原件在 `experiments/9iyb/strict/gt/attempts/487453-SS5XIkoQ/prepared/receptor.cif`。CA2 是从旧版序列和实测图生成的 CryoAtom2 受体，原件在 `experiments/9iyb/strict/ca2/attempts/487453-4Lc1TUwl/prepared/receptor.cif`。同一尝试的 `predictions/`、`evaluation/` 保存该条件的整图模型输出和晚版真值评价。两条件分别定位、匹配、生成姿态。实例编号均为 1，匹配区域编号均为 0，模型查找名次均为 1。全配体及 Stage3 合格分母均为 2，两者在 100% 预算内找回该实例。

|受体|区域体素数|预测区域／真实实例覆盖|A1D5Q、PG2 原始匹配分数|首选 RMSD，零基 SDF 索引|前五最佳 RMSD，模型名次及零基 SDF 索引|
|---|---:|---|---|---|---|
|GT|342|64.33%／77.19%|2.4375、6.34375|1.599 Å，1|1.443 Å，第 4 名，11|
|CA2|408|57.60%／82.46%|3.75、6.5625|1.597 Å，2|1.455 Å，第 4 名，36|

两种覆盖分别为同一体素交集除以预测区域和真实实例的体素数；本例两项都达到 30%。姿态采用 25 个可见重原子的对称 RMSD，在实验图原坐标系计算。模型实际比较的是 PG2 与磷脂 A1D5Q 的无立体标记连接图。以上结果支持在这两个候选中找回 PG2 连接图，且生成的重原子位置接近晚版。

## 按实际三维坐标检查化学构型

9IYB v2.0 CIF 中 PG2 的化学组分字典规定 C8 为 R、C9 为 S、C12 为 R、C15 为 S，双键 C5=C6 为 Z、C13=C14 为 E。按 CCD 名字从每份原始 SDF 的重原子拓扑还原坐标，清除既有立体标记，再由三维结构独立指派 CIP 构型。表中末两列是 C4–C5–C6–C7、C12–C13–C14–C15 的实测二面角。每条双键两端都只有一个碳取代基；理想顺式接近 0°，理想反式接近 ±180°。接近直角的结构严重扭曲，不适合据此宣称准确恢复几何。[PG2 字典](https://www.rcsb.org/ligand/PG2)

|来源|C8 / C9 / C12 / C15|符合字典的中心|C5=C6|C13=C14|
|---|---|---:|---:|---:|
|v2.0 坐标|R / S / R / S|4/4|−179.9°|179.7°|
|GT 模型首选|R / S / R / R|3/4|−51.9°|−155.8°|
|GT 模型第 4 名|S / S / S / R|1/4|151.9°|−171.4°|
|CA2 模型首选|S / S / R / S|3/4|−67.8°|152.1°|
|CA2 模型第 4 名|R / S / S / R|2/4|−92.5°|−96.8°|

晚版 PG2 的 4 个手性中心与字典相符，其 C5=C6 在三维坐标中却接近反式。模型的两个首选分别反转一个手性中心，双键还存在不同程度的扭曲。候选页并列保留实际位置误差和几何检查。稳定图名为 `@@backup-9iyb-prostaglandin-d2-recovery`。逐图科学文件和收据在论文仓库 `画图/画图代码/BACKUP/9IYB/`，原生会话在 `画图/Chimera/BACKUP/9IYB/`。服务器本说明位于 `/storage/penghongen/LigandSeek/ligand_finding_v1/figures/9iyb/trace.md`。

