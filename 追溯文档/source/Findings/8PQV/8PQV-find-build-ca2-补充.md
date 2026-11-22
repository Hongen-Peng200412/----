# 8PQV 给定身份建模的图像来源

4 个后补核苷酸均在全图前 4 个区域找到。给定各自身份后，4 个首选姿态的重原子 RMSD 为 0.944–1.046 Å。A4704 的 ANP 首选距晚版 0.944 Å，4 个核糖中心和 2 个磷中心均与晚版相同。此前严格实验在此处选错身份。A4702 的 ATP 第 5 姿态为 0.850 Å，6 项均一致。A4703 首选 1.015 Å，但前五各有至少一个构型不同。

图中显示 8pqv-A-4704-ANP。蓝色为后版参考，橙色为模型首选，绿色为本次 Find 区域，灰色网格为实验主图。本图给定化学身份，配体放置中心为当次 Find 的区域质心。后版参考参与区域与实例的配对和姿态评价。实际运行目录为 `/storage/penghongen/LigandSeek/ligand_finding_v1/supplement_20261122/8pqv/find-build/ca2/attempts/487453-first`。正式命令和预算见[实验日志](<C:/Users/15919/Desktop/_codex_worktrees/LigandSeek-ligand-finding/Findings/cases/8pqv/find-build.md>)。[全部实例和阴性记录](<C:/Users/15919/Desktop/_codex_worktrees/LigandSeek-ligand-finding/Findings/cases/8pqv/补充科学分析.md>)

整张实验主图由来源清单中的 experiment.map.gz 无损解压。同受体专属的 sim.npy 按其 sim.npz 的 ZYX 顺序、XYZ 体素步长和体素中心原点保存。Find 区域由本次 F2_blobs.npz 中的候选编号取整数体素，还原到 exp.npz 的网格。二值区域外保留一圈空体素。对每个区域以原体素均值核对其世界坐标中心与正式 result.json。重原子和立体中心的对应由逐姿态登记保留。首选、前五最低 RMSD 的姿态和该位点全部 50 个构象均从本次 Build 的 SDF 原件读取。只有相机角度沿用了同一实例先前的配图。

[正式原件、服务器路径和 SHA-256](source_reads.json) · [逐姿态计算](site_analysis.json) · [模型编号和原件](models.json) · [实验图与模拟图网格](volume_grid.json) · [所示预测](panel.json)

初始与最终会话均内嵌全部体素。独立进程重开后，整张实验图和模拟图的全部体素缓冲区 SHA-256 一致，最终会话的 1200 × 900 像素渲染与原导出逐像素相同。[独立重开收据](reopening.json)

本说明的服务器位置为 `/storage/penghongen/LigandSeek/ligand_finding_v1/supplement_20261122/figures/8pqv/find-build/ca2/trace.md`，D 盘原件镜像为 `D:/AdaLigand_LigandFinding/server/storage/penghongen/LigandSeek/ligand_finding_v1/supplement_20261122/figures/8pqv/find-build/ca2/trace.md`。

## 核糖碳与磷原子如何计数

ANP 的化学组分表在四个核糖碳（C1′–C4′）上给出原子立体标记。所用中性 SMILES 还通过指定 P=O 和 P–OH 的键级与质子化表示，在 PA、PB 标注了方向。本页合计的六项中，四项是核糖碳手性，其余两项按既定原子命名与映射核对磷周围的局部几何。
