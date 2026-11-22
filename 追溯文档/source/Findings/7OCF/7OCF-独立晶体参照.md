# 7OCF 谷氨酸 A1408 与独立晶体对照

本图比较原沉积 7OCF、LigandSeek 在 CryoAtom2 受体条件下的第 1 名与第 4 名、独立晶体 3TKD 的谷氨酸。稳定图名为 `@@backup-7ocf-crystal-glutamate`。原生面板、会话和逐条命令分别在论文仓库 `画图/Chimera/BACKUP/7OCF`。模型输出来自服务器 `/storage/penghongen/LigandSeek/ligand_finding_v1`，Windows 盘 `D:/AdaLigand_LigandFinding/server` 后接相同的服务器绝对路径。完整文件清单逐项记录绝对路径和 SHA-256。[逐文件清单](<C:/Users/15919/Desktop/论文草稿/画图/画图代码/BACKUP/7OCF/source_reads.json>)

## 原件与整体坐标系

- EMD-12806 原始主图来自 `inputs/7ocf/experiment.map.gz`，压缩 SHA-256 为 `d82b5f9ed5a309176860196c9020f03465ed8e9da5c3eb5fc8bc984040117cf1`。解压后为 320 × 320 × 320 的原始单精度体素，第一采样点在世界坐标原点，步长 1.07 Å。所有面板展示推荐等值面 0.02 内与配体附近有关的部分。共同显示范围取原沉积、晶体、模型第 1 和第 4 名所有重原子周围的 2.1 Å，采用相同的相机、范围和等值面。[EMD-12806](https://www.ebi.ac.uk/emdb/EMD-12806)
- `inputs/7ocf/old.cif` 是 7OCF v1.3，作者链 A、残基 1408、CCD GLU、标签链 P，九个可见重原子，缺 OXT。预登记主位点由 EMERALD 图 3e 的坐标识别，外部验证用的冷冻电镜原作者坐标不含后来 PDB 修订。CryoAtom2 实际受体取 `inputs/7ocf/prepared/ca2/receptor.cif`。原电镜局部分辨率约为 4.26 Å。[7OCF 原结构](https://www.rcsb.org/structure/7OCF) · [EMERALD 图 3e](https://pmc.ncbi.nlm.nih.gov/articles/PMC9976687/#Fig3)
- `inputs/7ocf/external_reference.json` 保存独立晶体 3TKD v1.4（1.45 Å）两个谷氨酸拷贝 A264、B264 到电镜世界坐标的配准矩阵及逐原子坐标。7OCF 目标所在链为 GluA1，晶体为突变 GluA2 配体结合域。以配体邻域 12 Å 内对应的 58 对同种受体残基 Cα 求刚体变换。比较主拷贝 B264 的 Cα RMSD 为 0.692 Å，敏感性拷贝 A264 为 0.700 Å。直接读取公开晶体原始字节复核，所有转移配体重原子与登记值相同。EMERALD 同图重新拟合的配体仅作外部文献记录，本图没有把该姿态画作模型预测。[3TKD 版本原件](https://files-versioned.wwpdb.org/pdb_versioned/data/entries/tk/pdb_00003tkd/pdb_00003tkd_xyz_v1-4.cif.gz)

## 区域、身份与姿态

严格 CryoAtom2 运行是 `experiments/7ocf/strict/ca2/attempts/489825-p1IY7eHZ`。从 `predictions/find/blobs/F2_blobs.npz` 按 `blob_index == 19` 取全部体素，网格来源 `predictions/find/inputs/density/7ocf/exp.npz`。对数组下标 (z,y,x) 逐轴反序后使用 `origin + ([x,y,z]+0.5)*voxel_size` 还原 Find 采样点，体素未裁剪，只为生成等值面增加一层零边。区域全图排名 20/34，双向覆盖分别为 71.59%、64.95%，未通过默认前景标记。GLU 属于 peptide_like，常规小分子口径无计费名次。

原始候选含 CTZ、GLU 和 PC1。Match 三个分数分别为 −0.926、2.609、−3.594，实际 Build 收到去手性标记的 GLU。由 `predictions/build/19/ranking.json` 和 `candidates.json` 核对样本与 `poses.sdf` 记录的对应。第 1 名为 sample_index=5、sdf_index=5；第 4 名为 sample_index=9、sdf_index=9。电镜原沉积和两份晶体均为 S，第 1、2、3 名均为 R，第 4、5 名为 S。第 4 名是前五名中同时保持 S 且改善的唯一姿态。早版受体没有在目标处找到区域；告知正确身份的 Find + Build 在 CA2 条件下得到相同坐标。[严格原始结果](<C:/Users/15919/Desktop/_codex_worktrees/LigandSeek-ligand-finding/Findings/cases/7ocf/results/strict/ca2.json>) · [两套条件的逐姿态对照](<C:/Users/15919/Desktop/_codex_worktrees/LigandSeek-ligand-finding/Findings/cases/7ocf/external_pose_comparison.json>)

旧版与预测统一按九个原子比较，固定原子世界坐标，在晶体侧各自交换两端等价氧，取四种对应中的最小整体 RMSD。相对晶体 B264，原沉积、第 1 名、第 4 名为 1.684、1.324、1.347 Å；对 A264 分别为 1.694、1.338、1.357 Å。侧链末端 CD、OE1、OE2 对 B264 的 RMSD 由原沉积的 2.661 降至第 4 名的 1.425 Å，但中段 CB、CG 由 1.134 增至 1.964 Å。原沉积和第 4 名只有 3/9 和 2/9 个原子中心处于主图推荐等值面内。此例支持“正确手性的前五姿态之一更接近独立晶体”，电镜图对末端朝向的额外判别有限。[坐标、手性和原图点取样](<C:/Users/15919/Desktop/论文草稿/画图/画图代码/BACKUP/7OCF/scientific_receipt.json>)

三组未获一对一归属的跨受体候选主要覆盖多个既有 PC1。它们未计入新增配体，也未出图。[事后逐体素核查和病例解释](<C:/Users/15919/Desktop/_codex_worktrees/LigandSeek-ligand-finding/Findings/cases/7ocf/谷氨酸与独立晶体比较.md>)
