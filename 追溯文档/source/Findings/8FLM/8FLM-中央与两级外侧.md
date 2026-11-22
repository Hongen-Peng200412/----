# 8FLM 的登记四处与二级外延

LigandSeek 病例分析组，2026-11-22。登记部分以 EMD-29282 的中央两份 Y6H 为实际沉积参照，以提前冻结的四份初级外侧模板作 X 类定位核查。两个相邻模板合进同一预测时保留为一个区域。事后部分另列再向两侧各延伸一个界面；不改变四个预登记位置的分母。第一级与第二级使用同一主图和同一作者等值 0.017。二级模板不属于沉积真值。[原数据](https://www.ebi.ac.uk/emdb/EMD-29282) · [原论文](https://pmc.ncbi.nlm.nih.gov/articles/PMC10907298/) · [Emap2lig 图 4e](https://pmc.ncbi.nlm.nih.gov/articles/PMC13252096/)

正式工作根为 /storage/penghongen/LigandSeek/ligand_finding_v1。GT 和 CA2 分别读取 experiments/8flm/strict/gt/attempts/487455-z0StPgoF 与 experiments/8flm/strict/ca2/attempts/487455-vOgeDzir。8FLM v1.2 的完整沉积坐标和实验图在 inputs/8flm/。figure/source_reads.json 给出实际受体、F2 原始区域、完整概率图、候选分数、排名与 SDF 和图原件的 D 盘绝对位置、服务器文件与 SHA-256。各图层世界坐标、名称和 SHA-256 在 figure/material_derivation.json。投影、主图和半图的三维取样、候选化学身份和实际首选的距离见 case/。初级外侧的相邻未建蛋白作为一次额外空间排除；已排除的邻体不当作真实沉积蛋白或独立样品。

登记区 CD、AB 的 CA2 Find 原始区域分别是 5、6（全图第 6、7）；两者分别合并了各侧两模板，各份 31 个重原子都在掩膜 1.5 Å 内。GT 无外侧定位。CA2 选择 1SY 和 9IM，只能说未选原论文提出的 Y6H。中央真值是两份 Y6H，两种受体均合成一区且实际选择其他候选。主图采用六幅原生 PNG，依次为 assembly、overview、gt-central、ca2-central、outer-AB、outer-CD。

事后区 13、14（第 14、15）均在三个候选中选择 Y6H；全图 300% 预算覆盖这两处。原位半图有弱信号，四个二级模板在正式主图等值下均仅 1/31 个原子达到。原文明确 C2 精修，镜像对应的主图和各独立半图局部值相关约 1，两端不能充作独立实验。独立制备的 8FLK v1.2 / EMD-29281 分辨率 4 Å，它自己的推荐等值 0.012，在二级延伸处没有任何模板原子达到。其坐标、主图、半图与元数据按所用准确下载字节存于 external_8flk/，定量文件为 case/独立8FLK的外延对照.json。事后图采用 far-ladder、far-AB、far-CD 三幅原生 PNG，独立 8FLK 只作定量说明。实际首选姿态只作相对于两份假设模板的同世界坐标 RMSD，未称为通过真值建模。[独立样品](https://www.rcsb.org/structure/8FLK) · [独立原图](https://www.ebi.ac.uk/emdb/EMD-29281)

服务器独立归档为 `/storage/penghongen/LigandSeek/ligand_finding_v1/figures/8flm/strict_registered_and_posthoc_20261122/`。native/ 保存 10 份带图层的 CXS、原生 PNG 和每幅逐行教程。figure/ 保存登记六联图与事后三联图、局部加工材料、原始命令、哈希与独立重开核验。case/ 保存预登记的原件与事后两种科学记录，保留了彼此的证据边界。论文工程本机同文追溯为 追溯文档/source/8FLM-中央与两级外侧.md。
