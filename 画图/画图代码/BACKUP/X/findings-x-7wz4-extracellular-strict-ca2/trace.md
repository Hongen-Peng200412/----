# findings-x-7wz4-extracellular-strict-ca2

本页考察 7WZ4 的胞外口袋。LigandSeek 用 CryoAtom2 受体（CA2）搜索整张图。原研究在 GPR88 胞外标记了未归属的细长密度。当前样品的区域 0 距口袋标记 5.92 Å，在考察排序候选时出现，未进入默认前景。配准两份样品后，有 70 个远离蛋白的采样点同时达到两张图各自的推荐等值，全部距两次预测的掩膜不超过 1 Å。此证据支持长链两亲性分子候选，化学种类未定。橙色为原沉积 R 链的四个口袋标记侧链，绿色只显示本条件的预测区域。

## 实验和参照

本页使用 7WZ4 的 extracellular pocket，实验条件为 strict-ca2，比较参照为 GPR88 apo and 2-PCCA-bound reconstructions, 7WZ4 and 7EJX。

## 服务器原始追溯与计算文件

- `/storage/penghongen/LigandSeek/ligand_finding_v1/figures/gpr88/trace.md`，SHA-256 `5c65834d0c48879b73b2650c53ae75b7beeb91eb07d1872f320949d3259a6ab4`。
- `/storage/penghongen/LigandSeek/ligand_finding_v1/inputs/7wz4/experiment.map.gz`，SHA-256 `f6e0426c54c8425939ad1e741fda7c09cfd8c93fc24fb96fa22bac98a0cbe360`。
- `/storage/penghongen/LigandSeek/ligand_finding_v1/inputs/7wz4/old.cif`，SHA-256 `79a24f23ccb12064d771010a151d9f968b4290829b6a85b7ef5fc3d98bd7d6c2`。
- `/storage/penghongen/LigandSeek/ligand_finding_v1/experiments/7wz4/strict/ca2/attempts/487455-iEeyBfI6/predictions/find/blobs/F2_blobs.npz`，SHA-256 `fd0491162bfd8bf589d9492a48cb3dd3aeb2c12709ce1269fc706dd213be86b6`。
- `/storage/penghongen/LigandSeek/ligand_finding_v1/experiments/7wz4/strict/ca2/attempts/487455-iEeyBfI6/predictions/find/inputs/density/7wz4/exp.npz`，SHA-256 `c29cef12419130da0d536192618ae73b9bafaf72443c3cf85a6b8afa300c72db`。
- `/storage/penghongen/LigandSeek/ligand_finding_v1/experiments/7wz4/strict/ca2/attempts/487455-iEeyBfI6/predictions/match.json`，SHA-256 `0b3bf2f373733f7e41845218320f6926609abb3816aa989c568c7b0a258a6ef2`。

## 本地冻结记录与生产入口

- [strict.md](<frozen_records/strict.md>)，SHA-256 `1a3b6ed438a32df99ad11806f16da2e0939e49a3f2da26ae1000715fdddf197e`。
- [pocket_evidence.json](<frozen_records/pocket_evidence.json>)，SHA-256 `f96678bce8e5c711a755c9ea17197af0dc120433b8c510eb260721cb07535dde`。

[单页科学声明](<scene.json>)保存本页显示的原件位置、对象与取景。[重建程序](<../findings-x-5wj9-a179-strict-ca2/native_tools/rebuild.py>)读取此声明并调用论文仓库的 ChimeraX 启动器。服务器原件按 `D:/AdaLigand_LigandFinding/server` 镜像，可用 `LIGANDSEEK_SOURCE_MIRROR` 指定另一份镜像。

## 出版产物及重开检查

- [view.cxs](<../../../../Chimera/BACKUP/X/7WZ4/findings-x-7wz4-extracellular-strict-ca2/view.cxs>)，SHA-256 `5ad8e8e46c498656ead81b619ce0f5adbbd69f777f9dbd716635f3a1b3c06d36`。
- [view.png](<../../../../Chimera/BACKUP/X/7WZ4/findings-x-7wz4-extracellular-strict-ca2/view.png>)，SHA-256 `342b9552ee4f1e07a5b08b4687289959c448b477c6e59808c5a77c8b77f4753c`。

[独立进程重开凭据](<reopen.json>)记录图像尺寸、会话对象数，以及原图和重开图缩至 128 × 96 后的通道平均绝对差（0–255）。

## 本地同文的实验说明

服务器上的原始说明在本地逐字节保存。[GPR88-胞外密度](<../../../../../追溯文档/source/Findings/GPR88/GPR88-胞外密度.md>)。

历史说明中的相对路径按实验工作树解析，完整上下文见[strict.md](<C:/Users/15919/Desktop/_codex_worktrees/LigandSeek-ligand-finding/Findings/cases/7wz4/strict.md>)。
