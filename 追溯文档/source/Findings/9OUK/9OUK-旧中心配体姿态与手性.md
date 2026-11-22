# 9OUK 两次已知位点运行的原件与呈现

两种受体均给定早版 A1CEK B502 的 27 重原子质心 (136.913, 96.626, 131.732) Å，输入登记与修订 A1CEK D1 的质心相距 0.896 Å。两份实际 `scientific_input.json` 均传入同一非立体 SMILES，直接用原模型的 Build 接口。从相应运行的 `result.json.work_directory` 定位成功尝试；由 `selection.json` 核对建模中心，没有 Find 位点配对或 Match 候选竞争。v1.3、v2.0 和对应的实例归属各自核实，参考实例编号为 2，实际建模请求编号为 0。

地图为 2.69 Å 的 EMD-70867，当前主图与 2026-01-01 历史存档解压后的 MRC 均为 108001024 字节，SHA-256 同为 `d06b235c65a50a2778f2d66ef69db996ef21356f3df372875891a1bec0daf0b8`。三张视角使用同一图、同一相机、同一作者等密度 0.0513。[EMDB 作者等密度](https://pdbj.org/emnavi/quick.php?id=emdb-70867)

各条件按模型 `self_ranking` 递减，再按样本编号递增重建名次。用 `poses.json`、`candidates.json` 和真实 SDF 的编号逐一关联 50 个已评分样本。在旧版去配体受体的结果中，首选为样本 0、C17 为 R（1.904 Å），前五最近为第 5 名样本 3、S（1.547 Å）。CA2 首选为样本 12、S（1.511 Å），前五最近为第 3 名样本 21、S（0.961 Å）。前五最接近者依赖修订参考，模型首选不依赖它。两份输入均未编码手性。对 27 个重原子按保存键级的 CCD 图枚举两个对称映射，从实际 SDF 三维坐标重建手性。全分子在地图世界坐标系取误差较小的映射，三个互不重叠的基团沿用同一映射。原子位置的密度按原图三线性插值得到。

旧版的苯甲酰胺端距修订 3.703 Å，9 个原子均在作者等密度以下；CA2 首选该端为 2.476 Å，4 个原子进入该等密度，CA2 第 3 名为 1.519 Å、6 个原子进入。更为稳定的核心也有改善，早版 2.459 Å，CA2 首选 0.489 Å。完整姿态、分组以及密度取样结果见[科学收据](scientific_receipt.json)。

原始输入位于 `/storage/penghongen/LigandSeek/ligand_finding_v1/inputs/9ouk/`。真实受体与预测文件分别位于同根 `experiments/9ouk/build-only/gt/attempts/489825-z8Cyf3vz/` 和 `experiments/9ouk/build-only/ca2/attempts/489825-Vrq9vjUm/`，其中每次 Build 实际读取的受体单列于清单。28 件冻结原件逐字节复制到 `D:/AdaLigand_LigandFinding/server/` 后接相同的服务器路径。[服务器、镜像和 SHA-256](source_reads.json)

每一幅图从同一原始会话用原生命令调出视角，四个原始 SDF 分段保留源字节。紫色始终为该条件首选，绿色为该条件前五最近；两种颜色绝不代表固定的 R 或 S。四份 CXS 已在中间材料离线后独立重开，科学坐标和实验图体素均核验。[教程与原生面板](README.md) · [重开收据](reopening.json)

