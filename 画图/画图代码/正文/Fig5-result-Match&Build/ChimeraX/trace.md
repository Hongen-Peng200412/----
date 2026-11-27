# 正文 Fig. 3g–i 的 9WUP FAD 会话来源

[正文 PPT](../../../../PPT/stage2-stage3结果.pptx) 第 1 页的 g–i 分别嵌入三个最终 CXS 的原生导出。初始会话为三个视角提供共同材料。[正文追溯](../trace.md) 规定三维坐标、指标和原排名。

| 对象 | 服务器原件 | 本例 |
|---|---|---|
| 参考 FAD | `/storage/penghongen/AdaLigand/Ori_Data/smiles_assets/SMILE_coords/v1/9wup.npz` 与同根 `parse/9wup/occurrences.jsonl` | occurrence 2，A:1103，53 重原子 |
| g | `/storage/penghongen/PocketXMol/sampling/official-SMILES/test/C0/{occurrences.json,9wup/2/poses.sdf}` | 原 Top-1 sample 22，3.83 Å，35/53，0 对 |
| h | `/storage/penghongen/Adaligand_E2E/test/test_0/evaluation/GT/docking_results.jsonl`、同根 `inputs/stage3/real_candidates.jsonl` 与 `build/PocketXMol-tuned/GT/test/local-c1/9wup/4/{scientific_input.json,ranking.json,poses.sdf}` | LS-Find 预测 blob 4，给定 FAD 身份，原 Top-1 sample 26，0.52 Å，45/53，0 对 |
| i | `/storage/penghongen/Emap2lig/contour_level_20261026/build/build_occurrences.jsonl` 所指 `build/9wup/2/build_gate_job423330_20261026T202139_a2/build_struct/blob_4/blob_4_LIG_27.cif` | Emap 自身 blob 4，原 rank 1，1.79 Å，39/53，14 对 |
| 全受体与实验图 | `/storage/penghongen/AdaLigand/Ori_Data/parse/9wup/receptor_tokens.npz`，同根 `density/9wup/{exp.npy,exp.npz}` | 16,354 个受体原子，238³ 全图，推荐等值 0.2613414526 |

D 为达到推荐密度阈值的配体重原子比例。原实验数组以 ZYX 保存，体素中心的世界 XYZ 由网格边界原点加半步长得到。碰撞按真实三维距离严格小于两原子范德华半径和的 0.75 倍计算。h 给定中心为 (96.04286365, 102.42815191, 139.08251335) Å。旧 DG 沉积中心 sample 18 通过 `/storage/penghongen/PocketXMol/sampling/local_cov-C-T0-RA/test/C0/9wup/2/poses.sdf` 校验，保留在隐藏的 #5。

## 作者初始材料

旧基线 `D:/BACK_UP/古法Chimera/stage3/初始材料_9WUP.cxs` 也存于服务器 `/home/penghongen/manuscript_full_history/LigandSeek/runs/sync-20261106T135903Z-d1ad9ddc/project/画图/古法Chimera/stage3/初始材料_9WUP.cxs`，SHA-256 为 `7817c933cbc79a51c961e93f484e9c814cb61a5c1b36295af3c713adf170ae54`。旧会话使用 `C<chain_index>:<res_index+1>` 作为 token 编号。下列映射由本例完整受体与沉积坐标核对。

| 旧编号 | 沉积身份 | 碰撞端点 |
|---|---|---|
| C0:803 | A Arg846 | NE |
| C0:804 | A Tyr847 | C、O、CB |
| C0:805 | A Tyr848 | N、CA、C |
| C0:821 | A Thr864 | O |
| C0:881 | A Thr924 | CG2 |
| C0:1021 | A Trp1064 | CB |

#1–#7 保留原受体、实验图、参考 FAD、三份旧 Top-1、原 14 对伪键以及旧命名集合。#8 载入新 h。#9–#12 按完整受体 `is_backbone` 拆为 4 个侧链红点、6 个主链红点、5 条侧链虚线、9 条主链虚线。14 对涉及 8 个不同配体原子，虚线连接 #6 和 #1 的原子；#7 在最终视角默认隐藏。#13 和 #14 是受体显示拷贝，分别供应四条发生侧链碰撞的侧链，以及原 5 Å 口袋中其余侧链和必要的局部卡通。

完整的原料字节散列、局部到完整受体轴的 14 对碰撞索引及显示残基集合见 [材料索引](材料索引.json)。

## 采用视角

[四份会话与导出](../../../../Chimera/BACKUP/stage2&3-visual/9WUP-FAD-ghi/README.md) 保存内嵌材料、显示状态与相机。默认展示 C0 的 801–808、819–832、834–844、879–886、1019–1024 五段肽链。五段按正文原生投影实际采用的 Cα 坐标逐一对应至完整受体，Cα 世界坐标误差小于 0.00001 Å。局部环区、螺旋、片层沿用沉积 mmCIF 标注，ChimeraX 按对应残基绘制三维卡通。三格采用参考 FAD 和三份现用预测共同确定的 PCA 方向与同尺度正交相机。参考 FAD 的 2 Å 邻域限定密度网格显示范围。生产与验收详见 [README.md](../README.md) 和 [重开记录](reopening.json)。

正式视图的 #15 由 `marker fromMesh` 取 #2 当前等值面的区域内三角边生成。灰网半径为 0.043 Å，采用 82% 不透明度，按三维深度与蛋白、配体相互遮挡。参考 FAD（#3）与预测构象的棒半径分别为 0.18 Å 和 0.24 Å，受体侧链（#13、#14）为 0.105 Å，#1 的局部主链短棒为 0.13 Å。#2 的体素用于阈值取样，#15 用于渲染。
