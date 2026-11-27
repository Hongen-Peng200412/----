# Fig. 3 的原生 PowerPoint 备份页

[BACKUP-ghi-v1.pptx](../../../../PPT/BACKUP-stage3&3/BACKUP-ghi-v1.pptx) 第 1 页保存换用 ChimeraX 前的完整 Fig. 3。g–i 的密度网、受体、配体和碰撞可在 PowerPoint 内逐层编辑。页面保留原图的 a–f、标题、指标、图例、双语备注和三格位置。

在项目根目录运行以下命令可生成一页候选稿。

```powershell
D:/Anaconda/python.exe -B -X utf8 "画图/画图代码/BACKUP/Build/9WUP-FAD-ghi/run.py"
```

[run.py](run.py) 进入备份版本的生产流程，[pack.py](pack.py) 负责备份页的装配与来源批注。科学输入、分子几何和版面共同使用[正文生产目录](../../../正文/Fig5-result-Match&Build/README.md)中的定义。产物 `candidate.pptx` 位于根 `temp` 中本次构建的目录下。图名、指标和服务器原件见[追溯记录](trace.md)。
