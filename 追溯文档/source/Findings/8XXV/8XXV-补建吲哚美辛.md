# 8XXV 中后来补建的吲哚美辛

人源前列腺素 D₂ 受体 2 的冷冻电镜图 EMD-38762 分辨率为 2.33 Å。PDB 8XXV 坐标 v1.0 没有吲哚美辛（IMN），v2.0 在作者 A 链残基 402（label asym G）建入该分子的全部 25 个重原子。本例考察从整张实验图自行定位、在给定的两种分子中选择化学身份，以及相对 v2.0 的世界坐标建模误差。[8XXV 修订历史](https://www.rcsb.org/versions/8XXV) · [EMD-38762 作者等值面](https://www.ebi.ac.uk/emdb/api/entry/map/38762)

## 实验输入、命令和实际原件

实验根为 `/storage/penghongen/LigandSeek/ligand_finding_v1/`。其下 `inputs/8xxv/provenance.json` 给出两版坐标、去配体受体、序列和原始地图的来源。早版与晚版 CIF 的 SHA-256 分别为 `75a047d7e96e77f33f51c9855683ec13c0514b4928907dd13babea38ba9dbcb3` 与 `d38c3bb04a23ce65ce1f32501c6f7a10760a88ee521e588afd914675efadb108`。2025-01-01 档案快照与当前压缩主图解压后的全部 MRC 字节一致，SHA-256 为 `18ea88fae55482c96eba651ae76c893b58acf80ae723f6ea6d4d2d91a81f5d07`。晚版配体任意重原子 10 Å 内共有 56 对早晚版同名受体 A 链 Cα，在原地图坐标系中的 RMSD 为 0.000 Å。原子间距离和姿态指标均未作额外刚体叠合。

正式实验在服务器的冻结代码目录中运行，作业号为 487453。首版提交 `0c0c24de9a6cb884d554878c6e22b416b0cda4a6` 产生了两种受体的准备文件。校正后的推理发行提交为 `d67b5725273d6c190077bedb72b3579d382ffcc2`，正式命令收据为实验根下的 `submitted-487453-3Uy5Ckwh/formal-commands.sh`。模型根为 `/storage/penghongen/LigandSeek/prepare_release_v1/models`，Find 种子为 0，Build 基础种子为 43200000。

```bash
bash Findings/cases/8xxv/strict.sh
```

|条件|实际受体及准备记录|实际整图预测与晚版参考评价|
|---|---|---|
|GT，早版去配体受体|`experiments/8xxv/strict/gt/attempts/487453-tvKy9qiX/prepared/`|`experiments/8xxv/strict/gt/attempts/487453-rBquo9zz/{predictions,evaluation}/`|
|CA2，CryoAtom2 受体|`experiments/8xxv/strict/ca2/attempts/487453-dvIKqXhk/prepared/`|`experiments/8xxv/strict/ca2/attempts/487453-uyXgrTRY/{predictions,evaluation}/`|

两种受体采用同一原始地图，各自使用自身对应的模拟密度。GT 和 CA2 分别运行全图 Find。晚版实例编号均为 1，配对区域原编号均为 0，均排第 1，且是第一次计费。全配体和 Stage3 合格实例分母均为 2，故两条件在 100% 预算内找回该实例。实际 Match 轴依次为磷脂 A1D5Q、吲哚美辛 IMN，均成功编码。GT 的两分子原始分数依次为 1.65625 和 4.84375，CA2 为 2.03125 和 6.6875。两个预测区域的首选身份均是 IMN。

|条件|预测区域体素数|区域覆盖／实例覆盖|模型排名|原 sample_index／SDF 内零基索引|25 重原子对称 RMSD／氯原子位移|
|---|---:|---|---|---|---|
|GT|180|84.44%／55.68%|1，模型首选|5／5|1.730 Å／2.208 Å|
|GT|180|84.44%／55.68%|5，前五按参考选优|11／11|1.464 Å／1.148 Å|
|CA2|231|80.09%／67.77%|1，模型首选|44／44|6.706 Å／14.474 Å|
|CA2|231|80.09%／67.77%|4，前五按参考选优|13／13|6.628 Å／14.304 Å|

区域覆盖是交集体素数除以预测区域体素数。实例覆盖是同一交集除以参考实例体素数。两项都须至少为 30%。RMSD 依据 `ranking.json` 中的模型自评分确定前 1、前 5 个构象，使用 `candidates.json` 核对实际 SDF 索引，并与 `evaluation/build.json` 的 25 原子 RMSD 逐一交叉核验。全 50 个构象中的最佳误差分别为 GT 1.380 Å、CA2 1.317 Å，后者说明 CA2 采样曾接近参考，排入前五的姿态仍与参考朝向不符。

完整原图的 320 × 320 × 320 个采样点步长为 0.73 Å。本图显示作者推荐的 0.16 等值面，三线性插值得到 25 个参考原子中心中有 11 个达到该值。化学身份表现以实际给出的闭集为准。稳定图名为 `@@backup-8xxv-indomethacin-recovery`，制图和哈希收据位于论文仓库 `画图/画图代码/BACKUP/8XXV/`，初始会话、各子图最终会话与独立教程位于 `画图/Chimera/BACKUP/8XXV/`。服务器本说明位于 `/storage/penghongen/LigandSeek/ligand_finding_v1/figures/8xxv/trace.md`。

