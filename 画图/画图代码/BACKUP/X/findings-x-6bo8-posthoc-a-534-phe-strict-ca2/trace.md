# findings-x-6bo8-posthoc-a-534-phe-strict-ca2

本页考察 6BO8 的A 链 PHE534 附近。LigandSeek 用 CryoAtom2 受体（CA2）搜索整张图。在前期登记的位点之外，原始实验图有 112 个达到推荐等值且距已建蛋白至少 3 Å 的 GT 预测体素。两次推理掩膜交集占 GT 的 94.7%、占 CA2 的 95.9%。图中显示当前条件的区域 10；附近重复出现的信号提示额外候选位置，成分仍未知。 橙色标出沉积受体的参照侧链。

## 实验和参照

本页使用 6BO8 的 near A 534 PHE，实验条件为 strict-ca2，比较参照为 EMD-7120 protein-excluded density; corresponding other receptor mask。

## 服务器原始追溯与计算文件

- `/storage/penghongen/LigandSeek/ligand_finding_v1/figures/6bo8/trace.md`，SHA-256 `2d00eb09839bae034c729456fcc8294037b51d2d17c044223465cdb8caa244b7`。
- `/storage/penghongen/LigandSeek/ligand_finding_v1/inputs/6bo8/experiment.map.gz`，SHA-256 `a250851516b3c1161216f79bd7a55ce5410dfece340838b6cdbf3af4cae1ac18`。
- `/storage/penghongen/LigandSeek/ligand_finding_v1/experiments/6bo8/strict/ca2/attempts/487455-dKalcXgT/prepared/receptor.cif`，SHA-256 `e0dd712ed7a7620a3485bcdc28c4fa38e7a7a58308ce034cde22d7035b0f056e`。
- `/storage/penghongen/LigandSeek/ligand_finding_v1/experiments/6bo8/strict/ca2/attempts/487455-dKalcXgT/predictions/find/blobs/F2_blobs.npz`，SHA-256 `5fc2d38fa9aaa5fa47744c5ffcf1bdfe7960c377d84f22703812d4166c7be9fe`。
- `/storage/penghongen/LigandSeek/ligand_finding_v1/experiments/6bo8/strict/ca2/attempts/487455-dKalcXgT/predictions/find/inputs/density/6bo8/exp.npz`，SHA-256 `dc6080da855b1bc0687586f417583a5c01ce0a5d00146ea6cbb82a2b292f21ea`。
- `/storage/penghongen/LigandSeek/ligand_finding_v1/experiments/6bo8/strict/ca2/attempts/487455-dKalcXgT/predictions/match.json`，SHA-256 `61dae90fed22a04f6a38b32cc8f3fbbe3fef6a8d39b46b40d8e7eca42fc49062`。
- `/storage/penghongen/LigandSeek/ligand_finding_v1/inputs/6bo8/old.cif`，SHA-256 `7e32adb913cbb4c457a4d86dd04a6dac93ea2959c6a56d5a67e1c29b363fd0a4`。

## 本地冻结记录与生产入口

- [正式口袋体素证据.json](<../findings-x-6bo8-a-site2-strict-ca2/frozen_records/正式口袋体素证据.json>)，SHA-256 `aec5df132ce86b50a46cc1915ed83436ac877f6065a6de6f45c07ead608b0443`。
- [严格整图与文献口袋.md](<../findings-x-6bo8-a-site2-strict-ca2/frozen_records/严格整图与文献口袋.md>)，SHA-256 `81293d27f5f2f322698712241fcefd0d6483c137a6ed1fb0126bb0681899b185`。

[单页科学声明](<scene.json>)保存本页显示的原件位置、对象与取景。[重建程序](<../findings-x-5wj9-a179-strict-ca2/native_tools/rebuild.py>)读取此声明并调用论文仓库的 ChimeraX 启动器。服务器原件按 `D:/AdaLigand_LigandFinding/server` 镜像，可用 `LIGANDSEEK_SOURCE_MIRROR` 指定另一份镜像。

## 出版产物及重开检查

- [view.cxs](<../../../../Chimera/BACKUP/X/6BO8/findings-x-6bo8-posthoc-a-534-phe-strict-ca2/view.cxs>)，SHA-256 `48ca48895393c56f36606648f95627f3117a6ab599c6605b61564886e3f30d48`。
- [view.png](<../../../../Chimera/BACKUP/X/6BO8/findings-x-6bo8-posthoc-a-534-phe-strict-ca2/view.png>)，SHA-256 `da15fbc90a3ac73d57125d78a491a0bb0b7837aa58cdff9eff6fa391e814fe72`。

[独立进程重开凭据](<reopen.json>)记录图像尺寸、会话对象数，以及原图和重开图缩至 128 × 96 后的通道平均绝对差（0–255）。

## 本地同文的实验说明

服务器上的原始说明在本地逐字节保存。[6BO8-文献口袋与整图盲检](<../../../../../追溯文档/source/Findings/6BO8/6BO8-文献口袋与整图盲检.md>)。
