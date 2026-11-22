# findings-x-7ejx-extracellular-strict-ca2

本页考察 7EJX 的胞外口袋。LigandSeek 用 CryoAtom2 受体（CA2）搜索整张图。原研究在 GPR88 胞外标记了未归属的细长密度。当前样品的区域 0 距口袋标记 6.64 Å，进入默认前景。配准两份样品后，有 70 个远离蛋白的采样点同时达到两张图各自的推荐等值，全部距两次预测的掩膜不超过 1 Å。此证据支持长链两亲性分子候选，化学种类未定。橙色为原沉积 R 链的四个口袋标记侧链，绿色只显示本条件的预测区域。

## 实验和参照

本页使用 7EJX 的 extracellular pocket，实验条件为 strict-ca2，比较参照为 GPR88 apo and 2-PCCA-bound reconstructions, 7WZ4 and 7EJX。

## 服务器原始追溯与计算文件

- `/storage/penghongen/LigandSeek/ligand_finding_v1/figures/gpr88/trace.md`，SHA-256 `5c65834d0c48879b73b2650c53ae75b7beeb91eb07d1872f320949d3259a6ab4`。
- `/storage/penghongen/LigandSeek/ligand_finding_v1/inputs/7ejx/experiment.map.gz`，SHA-256 `8c54c898b8bc3f3e60157b4cd20fbeba86aac451302d8aead1609da550554a7d`。
- `/storage/penghongen/LigandSeek/ligand_finding_v1/inputs/7ejx/old.cif`，SHA-256 `7d2e4171b7e565ead6a4cbd4eeb2b4c4cc1ba9aef8b1b07617aa5b07c241a2e5`。
- `/storage/penghongen/LigandSeek/ligand_finding_v1/experiments/7ejx/strict/ca2/attempts/487455-wiM1OI0G/predictions/find/blobs/F2_blobs.npz`，SHA-256 `8085e1409fe8d4c947a7c67bc662d61149a4cc66c2411be26d319444e841808e`。
- `/storage/penghongen/LigandSeek/ligand_finding_v1/experiments/7ejx/strict/ca2/attempts/487455-wiM1OI0G/predictions/find/inputs/density/7ejx/exp.npz`，SHA-256 `c0c85db43ac7c9d1cd401291eaad362a9690a68d00f8048e6f6ba772623fc1c1`。
- `/storage/penghongen/LigandSeek/ligand_finding_v1/experiments/7ejx/strict/ca2/attempts/487455-wiM1OI0G/predictions/match.json`，SHA-256 `19031fa296cf86d7ee371604d702b7cf3064b1fb09c6644bcae09934406d8e6f`。

## 本地冻结记录与生产入口

- [strict.md](<frozen_records/strict.md>)，SHA-256 `98bebec7557bad8fb325ccc77a185893500d217e72f0ff628d5cc26eb1762160`。
- [pocket_evidence.json](<frozen_records/pocket_evidence.json>)，SHA-256 `f96678bce8e5c711a755c9ea17197af0dc120433b8c510eb260721cb07535dde`。

[单页科学声明](<scene.json>)保存本页显示的原件位置、对象与取景。[重建程序](<../findings-x-5wj9-a179-strict-ca2/native_tools/rebuild.py>)读取此声明并调用论文仓库的 ChimeraX 启动器。服务器原件按 `D:/AdaLigand_LigandFinding/server` 镜像，可用 `LIGANDSEEK_SOURCE_MIRROR` 指定另一份镜像。

## 出版产物及重开检查

- [view.cxs](<../../../../Chimera/BACKUP/X/7EJX/findings-x-7ejx-extracellular-strict-ca2/view.cxs>)，SHA-256 `4e7e497c8e79a4b5a04dc499256109af4b1f59873d676718230aa38fb4e433a5`。
- [view.png](<../../../../Chimera/BACKUP/X/7EJX/findings-x-7ejx-extracellular-strict-ca2/view.png>)，SHA-256 `bdc43b9806a0e3dadbd434b7c22815a49d7faa3319fccaa8799e47c1f7438100`。

[独立进程重开凭据](<reopen.json>)记录图像尺寸、会话对象数，以及原图和重开图缩至 128 × 96 后的通道平均绝对差（0–255）。

## 本地同文的实验说明

服务器上的原始说明在本地逐字节保存。[GPR88-胞外密度](<../../../../../追溯文档/source/Findings/GPR88/GPR88-胞外密度.md>)。

历史说明中的相对路径按实验工作树解析，完整上下文见[strict.md](<C:/Users/15919/Desktop/_codex_worktrees/LigandSeek-ligand-finding/Findings/cases/7ejx/strict.md>)。
