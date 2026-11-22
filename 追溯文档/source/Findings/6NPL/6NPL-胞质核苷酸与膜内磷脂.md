# 6NPL 的两个胞质核苷酸口袋与膜内磷脂

斑马鱼 NKCC1 的整图预测将登记的 B 链位点列为第 1，将对侧 A 链列为第 2。两种受体在 B 链分别选 ADP 和 ATP。在 A 链都选 ATP，但不同姿态把第三个磷酸放在不同位置。独立人源样品支持口袋位置。 [完整科学分析](C:/Users/15919/Desktop/_codex_worktrees/LigandSeek-ligand-finding/Findings/cases/6npl/科学分析.md)

|原生视角|会话|原图|单行命令与图例|
|---|---|---|---|
|两个胞质口袋与膜内磷脂|[CXS](C:/Users/15919/Desktop/论文草稿/画图/Chimera/BACKUP/6NPL/initial.cxs)|全复合物|[教程](C:/Users/15919/Desktop/论文草稿/画图/Chimera/BACKUP/6NPL/initial.md)|
|登记 B 口袋的 GT 首选 ADP|[CXS](C:/Users/15919/Desktop/论文草稿/画图/Chimera/BACKUP/6NPL/B-gt.cxs)|[PNG](C:/Users/15919/Desktop/论文草稿/画图/Chimera/BACKUP/6NPL/B-gt.png)|[教程](C:/Users/15919/Desktop/论文草稿/画图/Chimera/BACKUP/6NPL/B-gt.md)|
|登记 B 口袋的 CA2 首选 ATP|[CXS](C:/Users/15919/Desktop/论文草稿/画图/Chimera/BACKUP/6NPL/B-ca2.cxs)|[PNG](C:/Users/15919/Desktop/论文草稿/画图/Chimera/BACKUP/6NPL/B-ca2.png)|[教程](C:/Users/15919/Desktop/论文草稿/画图/Chimera/BACKUP/6NPL/B-ca2.md)|
|人源全 ATP 与斑马鱼同图 ADP 的磷酸端|[CXS](C:/Users/15919/Desktop/论文草稿/画图/Chimera/BACKUP/6NPL/B-human.cxs)|[PNG](C:/Users/15919/Desktop/论文草稿/画图/Chimera/BACKUP/6NPL/B-human.png)|[教程](C:/Users/15919/Desktop/论文草稿/画图/Chimera/BACKUP/6NPL/B-human.md)|
|运行后 A 口袋的 GT 首选 ATP|[CXS](C:/Users/15919/Desktop/论文草稿/画图/Chimera/BACKUP/6NPL/A-gt.cxs)|[PNG](C:/Users/15919/Desktop/论文草稿/画图/Chimera/BACKUP/6NPL/A-gt.png)|[教程](C:/Users/15919/Desktop/论文草稿/画图/Chimera/BACKUP/6NPL/A-gt.md)|
|运行后 A 口袋的 CA2 首选 ATP|[CXS](C:/Users/15919/Desktop/论文草稿/画图/Chimera/BACKUP/6NPL/A-ca2.cxs)|[PNG](C:/Users/15919/Desktop/论文草稿/画图/Chimera/BACKUP/6NPL/A-ca2.png)|[教程](C:/Users/15919/Desktop/论文草稿/画图/Chimera/BACKUP/6NPL/A-ca2.md)|
|跨膜区 4 号区域与七份沉积磷脂|[CXS](C:/Users/15919/Desktop/论文草稿/画图/Chimera/BACKUP/6NPL/merged-POV.cxs)|[PNG](C:/Users/15919/Desktop/论文草稿/画图/Chimera/BACKUP/6NPL/merged-POV.png)|[教程](C:/Users/15919/Desktop/论文草稿/画图/Chimera/BACKUP/6NPL/merged-POV.md)|

## 追溯与重建

去配体沉积受体与 CryoAtom2 受体使用各自正式运行的网格、区域、候选分数、姿态排序和原始 SDF。各受体原件位于服务器 `/storage/penghongen/LigandSeek/ligand_finding_v1/experiments/6npl/strict/gt/attempts/489825-fx9Eg7AB`, `/storage/penghongen/LigandSeek/ligand_finding_v1/experiments/6npl/strict/ca2/attempts/489825-dFGT07OH`。输入主图与原始坐标取自 `/storage/penghongen/LigandSeek/ligand_finding_v1/inputs/6npl/`，42 个文件的逐字节副本与来源见 [原件清单](C:/Users/15919/Desktop/论文草稿/画图/画图代码/BACKUP/6NPL/source_reads.json)。论文图、会话、教程、公开原件与逐原子计算统一归档在 `/storage/penghongen/LigandSeek/ligand_finding_v1/figures/6npl/scientific_analysis/`；科学输入原件的本地镜像根目录为 `D:/AdaLigand_LigandFinding/server`。

同图作者 ADP 是 EMERALD-ID Fig. 4E 的解释，B 向 A 的转移只用于定位对侧口袋。独立人源 9C0E 是加入 ATP 的实验；7AIQ 是人源 KCC1，其沉积为 ATP 的两份实例均只含二磷酸骨架。聚焦图 EMD-0471 与 EMD-0473 共享原始样品。[公开文件路径、网址及摘要](C:/Users/15919/Desktop/论文草稿/画图/画图代码/BACKUP/6NPL/external_sources.json) · [坐标变换、胞质域聚焦与七份磷脂](C:/Users/15919/Desktop/论文草稿/画图/画图代码/BACKUP/6NPL/same_transporter_evidence.json) · [每副姿态与对应受体的原子接触](C:/Users/15919/Desktop/论文草稿/画图/画图代码/BACKUP/6NPL/pose_assessment.json)。

已有 CXS 均内嵌视角所用地图，可直接打开。若要从材料重建初态，先按原件清单恢复三个 CIF 文件至列出的 D 盘绝对路径，再将 [17 项图内输入](C:/Users/15919/Desktop/论文草稿/画图/画图代码/BACKUP/6NPL/native_inputs.zip) 按包内文件名解压到 `C:/Users/15919/AppData/Local/Temp/ligandseek-evidence-inputs/registered-X-panels/6npl`，然后在新窗口执行初态教程中的一行；后续视角直接从正式初态重建。原始体素按整数网格截取，预测区域在同一世界坐标中按实际体素中心显示。[哈希、空间原点及逐体素核验](C:/Users/15919/Desktop/论文草稿/画图/画图代码/BACKUP/6NPL/material_derivation.json) · [含保存的原生命令](C:/Users/15919/Desktop/论文草稿/画图/画图代码/BACKUP/6NPL/commands.json) · [独立重开收据](C:/Users/15919/Desktop/论文草稿/画图/画图代码/BACKUP/6NPL/reopen.json) · [单行命令重放收据](C:/Users/15919/Desktop/论文草稿/画图/画图代码/BACKUP/6NPL/command_replay.json)。
