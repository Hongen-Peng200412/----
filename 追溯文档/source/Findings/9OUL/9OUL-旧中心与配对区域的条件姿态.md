# 9OUL 两种 GT 建模中心的科学出处

9OUL 是与 9OTY、9OUK 同篇研究的另一张独立重构 EMD-70870。此处的 27 原子分子是 DEG-47（CCD A1CEK），在 v1.3 和 v2.0 均为作者链 C、503 位、label asym E，C17 都由实际沉积坐标判定为 S。两版固定地图坐标的对称 RMSD 为 2.656185 Å。未对配体重新做刚体拟合。原研究中同时存在另一种药物 SB-405483（CCD A1CEG，C502）。严格整图 GT 在两个真实口袋交换了身份，而严格 CA2 对 C503 没有达标区域。本页只展示给定正确非立体骨架条件下的建模。[9OUL 版本史](https://www.rcsb.org/versions/9OUL) · [EMD-70870](https://www.ebi.ac.uk/emdb/EMD-70870) · [原研究](https://doi.org/10.1038/s41586-025-09994-w)

服务器根为 `/storage/penghongen/LigandSeek/ligand_finding_v1/`。旧中心两次结果来自 `experiments/9oul/build-only/gt/attempts/487453-rd7D3y7C/` 和 `experiments/9oul/build-only/ca2/attempts/487453-rvv3X2EU/`。配对 Find 中心来自 `experiments/9oul/find-build/gt/attempts/487455-pzBjh2ZJ/`。各自的 selection.json、poses.json、scientific_input.json、ranking.json、candidates.json 与 50 个 SDF 分段按真实区域号、样本号、SDF 顺序逐一对应。旧中心请求的区域号为 0，Find 中心为 1，修订 C503 的物理参考实例始终为 2。原件清单同时冻结 `inputs/9oul/prepared/{gt,ca2}/receptor.cif`、两版沉积模型和相应地图、掩膜。D 盘目录为 `D:/AdaLigand_LigandFinding/server/` 后接相同服务器绝对路径。[原件与 SHA-256](source_reads.json) · [科学收据](scientific_receipt.json)

GT 旧中心的首选是样本 0（C17 R，1.683 Å），前五中最近的 S 是第 2 名样本 19（1.481 Å）；其前五整体最近为第 5 名 R（1.018 Å）。GT 的 Find 中心来自与 C503 双向覆盖 48.0%／66.2% 的第 2 个区域，给予正确骨架后首选样本 33 为 R（4.834 Å），前五中最近的 S 为第 3 名样本 25（1.682 Å）；前五整体最近为第 2 名 R（1.651 Å）。CA2 旧中心首选 11.156 Å（R），前五最近 9.181 Å（S）。参考坐标、输入骨架、实际 SDF 手性与自评分的作用分别登记。同样使用配对 Find 中心方案时，CA2 成功尝试 487455-pwr5zV0J 的 selection.json 记录 C503 无匹配区域，poses.json 中没有请求，预算扩大至 300% 时也没有可评姿态。GT 的两次输入中心相距 1.832 Å，采样种子也不同。

四个会话都内嵌完整原图和同次 GT Find 掩膜，均保留 4 个 SDF 原子模型、两种真实输入受体和两份完整沉积模型。为使 R、S 及其科学读数能回到原材料，复核 CXS 中源 SDF 坐标与每个 C17 原子在 ChimeraX 的实际名称。图像显示较高密度的 5.0 等值网格，EMDB 列出 0.2；0.2 对早版和修订版均覆盖所有 27 个重原子。三个视角的网格都只显示两版沉积 C503 重原子周围 2.1 Å；使用相同相机、同一张图与相同灰度。重开时将 6 项暂存输入（实验图、掩膜和 4 份分段 SDF）暂移后重开四个 CXS，比较全部地图体素、世界原子坐标和三个视角的 PNG。三份像素差均为零。[原生命令](commands.json) · [逐会话重开收据](reopening.json)

论文仓库的 `画图/Chimera/BACKUP/9OUL-relaxed/` 保存四份 CXS、三张 PNG 与三个逐条教程；`画图/画图代码/BACKUP/9OUL-relaxed/` 保存科学收据、参数、追溯和页面布局。服务器归档于 `/storage/penghongen/LigandSeek/ligand_finding_v1/figures/9oul-relaxed/`，原生会话等在其 `native/` 子目录。[重建方法](README.md) · [归档核验](server_trace_receipt.json)
