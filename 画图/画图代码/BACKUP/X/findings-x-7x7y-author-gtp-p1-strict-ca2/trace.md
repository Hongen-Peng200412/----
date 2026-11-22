# findings-x-7x7y-author-gtp-p1-strict-ca2

本页考察 7X7Y 的作者区域 1 的 GTP 假说。LigandSeek 用 CryoAtom2 受体（CA2）搜索整张图。原研究样品加入 ATP；EMERALD-ID 公开了 GTP 作为同图的另一种坐标解释。Match 在区域 1 首选 GTP。橙色为实际送交的第 1 名姿态（SDF 样本 43），蓝色为上述参照。以整分子全部重原子在目标地图固定坐标系进行对称等价比较，RMSD 为 1.380 Å，小于 2 Å。首选按模型排名，前五最近姿态的选择用到了参照。几何相近仍不足以证明本样品的化学身份和占有率。

## 实验和参照

本页使用 7X7Y 的 region 1 GTP，实验条件为 strict-ca2，比较参照为 EMERALD-ID same-map GTP。

## 服务器原始追溯与计算文件

- `/storage/penghongen/LigandSeek/ligand_finding_v1/figures/7x7y/scientific_analysis/trace.md`，SHA-256 `a84374ea3ad2c85d1c2d466dce4b0894e48e3bba8dc3b939e2bffd1ed5cc7e7a`。
- `/storage/penghongen/LigandSeek/ligand_finding_v1/inputs/7x7y/experiment.map.gz`，SHA-256 `aa295a612eadcc956facd5d5286b8fd4fd0dcebfc475198f021ae79ddc4f8e44`。
- `/storage/penghongen/LigandSeek/ligand_finding_v1/experiments/7x7y/strict/ca2/attempts/489825-ISdFUsfI/prepared/receptor.cif`，SHA-256 `ec7b019124147e7c2c31b76ce3f50c50459b4fcd7dcd3b407976004d4a535ba4`。
- `/storage/penghongen/LigandSeek/ligand_finding_v1/experiments/7x7y/strict/ca2/attempts/489825-ISdFUsfI/predictions/find/blobs/F2_blobs.npz`，SHA-256 `12a975d478014b6965262b6eff7a4c4cc6472e20080394fbe819ba3e1f278928`。
- `/storage/penghongen/LigandSeek/ligand_finding_v1/experiments/7x7y/strict/ca2/attempts/489825-ISdFUsfI/predictions/find/inputs/density/7x7y/exp.npz`，SHA-256 `31e149054baf50b675f763c48ca1517c641f5c2d84b8f8344e5db2b9aba58a57`。
- `/storage/penghongen/LigandSeek/ligand_finding_v1/experiments/7x7y/strict/ca2/attempts/489825-ISdFUsfI/predictions/match.json`，SHA-256 `4968d567bcc80c6d5de572ba88a0fd8e57ceaec64e5548c3e2238c4142be9d2d`。
- `/storage/penghongen/LigandSeek/ligand_finding_v1/experiments/7x7y/strict/ca2/attempts/489825-ISdFUsfI/predictions/build/1/poses.sdf`，SHA-256 `efd58dbdb211f9144ef77881a9d88905a342e014a76b37cf1a277b621e308927`。
- `/storage/penghongen/LigandSeek/ligand_finding_v1/experiments/7x7y/strict/ca2/attempts/489825-ISdFUsfI/predictions/build/1/ranking.json`，SHA-256 `943dca1cf37a836db0aa1fc979cb750231759134edc4d275d93b2edfb6d2147e`。

## 本地冻结记录与生产入口

- [ca2_spatial_verification.json](<frozen_records/ca2_spatial_verification.json>)，SHA-256 `e32c18f542c4b4cb2789edb8c190cd58f54e144789d0b0f3e8756180273e44c2`。
- [published_alternatives.json](<frozen_records/published_alternatives.json>)，SHA-256 `83c5b575edf6cf1807caa2fd4882188ba16b35ce7b6ee9f27b35b389d6991c43`。

[单页科学声明](<scene.json>)保存本页显示的原件位置、对象与取景。[重建程序](<../findings-x-5wj9-a179-strict-ca2/native_tools/rebuild.py>)读取此声明并调用论文仓库的 ChimeraX 启动器。服务器原件按 `D:/AdaLigand_LigandFinding/server` 镜像，可用 `LIGANDSEEK_SOURCE_MIRROR` 指定另一份镜像。

## 出版产物及重开检查

- [view.cxs](<../../../../Chimera/BACKUP/X/7X7Y/findings-x-7x7y-author-gtp-p1-strict-ca2/view.cxs>)，SHA-256 `73168899f1d10dc94532a60f0c111bb109f452b9f204cc11ad9b6bed1f344fe0`。
- [view.png](<../../../../Chimera/BACKUP/X/7X7Y/findings-x-7x7y-author-gtp-p1-strict-ca2/view.png>)，SHA-256 `10a76897946701ab570af2ed77d4fd69139c0135d5222dc327e1727f5262f46b`。

[独立进程重开凭据](<reopen.json>)记录图像尺寸、会话对象数，以及原图和重开图缩至 128 × 96 后的通道平均绝对差（0–255）。

## 本地同文的实验说明

服务器上的原始说明在本地逐字节保存。[7X7Y-两个核苷酸口袋](<../../../../../追溯文档/source/Findings/7X7Y/7X7Y-两个核苷酸口袋.md>)。

历史说明中的相对路径按实验工作树解析，完整上下文见[posthoc_symmetry.md](<C:/Users/15919/Desktop/_codex_worktrees/LigandSeek-ligand-finding/Findings/cases/7x7y/posthoc_symmetry.md>)。

历史说明中的相对路径按实验工作树解析，完整上下文见[科学分析.md](<C:/Users/15919/Desktop/_codex_worktrees/LigandSeek-ligand-finding/Findings/cases/7x7y/科学分析.md>)。
