# 5JZC 给定身份建模的图像来源

7 份后补 ANP 在 200% 全图预算内均达到双向覆盖 30%，全部首选姿态的 31 个重原子 RMSD 为 1.261–1.761 Å。C600 和 E600 的首选姿态与晚版对应的 4 个核糖中心及 2 个磷中心均一致。独立 Find 对 C600 给出的区域编号为 1，排全图第 2。严格条件的候选集合本来也只有 ANP。

图中显示 5jzc-C-600-ANP。蓝色为后版参考，橙色为模型首选，绿色为本次 Find 区域，灰色网格为实验主图。本图给定化学身份，配体放置中心为当次 Find 的区域质心。后版参考参与区域与实例的配对和姿态评价。实际运行目录为 `/storage/penghongen/LigandSeek/ligand_finding_v1/supplement_20261122/5jzc/find-build/ca2/attempts/487455-first`。正式命令和预算见[实验日志](<C:/Users/15919/Desktop/_codex_worktrees/LigandSeek-ligand-finding/Findings/cases/5jzc/find-build.md>)。[全部实例和阴性记录](<C:/Users/15919/Desktop/_codex_worktrees/LigandSeek-ligand-finding/Findings/cases/5jzc/补充科学分析.md>)

整张实验主图由来源清单中的 experiment.map.gz 无损解压。同受体专属的 sim.npy 按其 sim.npz 的 ZYX 顺序、XYZ 体素步长和体素中心原点保存。Find 区域由本次 F2_blobs.npz 中的候选编号取整数体素，还原到 exp.npz 的网格。二值区域外保留一圈空体素。对每个区域以原体素均值核对其世界坐标中心与正式 result.json。重原子和立体中心的对应由逐姿态登记保留。首选、前五最低 RMSD 的姿态和该位点全部 50 个构象均从本次 Build 的 SDF 原件读取。只有相机角度沿用了同一实例先前的配图。

[正式原件、服务器路径和 SHA-256](source_reads.json) · [逐姿态计算](site_analysis.json) · [模型编号和原件](models.json) · [实验图与模拟图网格](volume_grid.json) · [所示预测](panel.json)

初始与最终会话均内嵌全部体素。独立进程重开后，整张实验图和模拟图的全部体素缓冲区 SHA-256 一致，最终会话的 1200 × 900 像素渲染与原导出逐像素相同。[独立重开收据](reopening.json)

本说明的服务器位置为 `/storage/penghongen/LigandSeek/ligand_finding_v1/supplement_20261122/figures/5jzc/find-build/ca2/trace.md`，D 盘原件镜像为 `D:/AdaLigand_LigandFinding/server/storage/penghongen/LigandSeek/ligand_finding_v1/supplement_20261122/figures/5jzc/find-build/ca2/trace.md`。

## 核糖碳与磷原子如何计数

ANP 的化学组分表在四个核糖碳（C1′–C4′）上给出原子立体标记。所用中性 SMILES 还通过指定 P=O 和 P–OH 的键级与质子化表示，在 PA、PB 标注了方向。本页合计的六项中，四项是核糖碳手性，其余两项按既定原子命名与映射核对磷周围的局部几何。
