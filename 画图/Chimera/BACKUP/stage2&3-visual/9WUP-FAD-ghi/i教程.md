# i　Emap2lig-Build

打开同目录的 initial.cxs，将下列整行复制到 ChimeraX 命令栏并回车。

```text
windowsize 1080 540; set bgColor white; lighting soft; graphics silhouettes false; hide #1 atoms; hide #1 cartoons; dssp #1; setattr (#1/C0:801-802,807-808,824-825,829-832,834,880-882,1022-1024) residues ss_type 0; setattr (#1/C0:838-844,883-886) residues ss_type 1; setattr (#1/C0:803-806,819-823,826-828,835-837,879,1019-1021) residues ss_type 2; cartoon (#1/C0:801-808,819-832,834-844,879-886,1019-1024) smooth 0 suppressBackboneDisplay false; color #1 #82916F; transparency #1 65 target c; show #1/C0:804-805,821@N,CA,C,O atoms; show #1/C0:803@NE atoms; show #1/C0:804,1021@CB atoms; show #1/C0:881@CG2 atoms; style #1 stick; size #1 stickRadius 0.13; size #13,14 stickRadius 0.105; transparency (#1/C0:803@NE | #1/C0:804,1021@CB | #1/C0:881@CG2) 100 target a; show #1,3,13,15 models; hide #2 models; hide #4-12,14 models; lighting model #15 directional true shadows false multiShadow false depthCue false; transparency #15 18 target ab; show #3 atoms; style #3 stick; size #3 stickRadius 0.18; color #3 #279D98; camera ortho; view matrix camera -0.776139542,0.0198986728,0.630247137,148.501737,0.0601114482,0.997284828,0.0425392293,105.452864,-0.627689433,0.0709014461,-0.775228328,73.7278421; zoom pixelSize 0.03396928663; cofr #3; show #6 models; show #6 atoms; style #6 stick; size #6 stickRadius 0.24; color #6 #94669C; show #9-12 models; wait 3
```

## 逐行讲解

1. `windowsize 1080 540`　把绘图窗口设为和原生 PPT 面板相同的 2∶1。
2. `set bgColor white`　使用白色论文背景。
3. `lighting soft`　用柔光保留卡通带形和原子棒的明暗。
4. `graphics silhouettes false`　使用分子本身的色阶勾勒形状。
5. `hide #1 atoms`　先收起完整受体中的原子棒。
6. `hide #1 cartoons`　先收起完整受体的卡通，下面只显示口袋局部。
7. `dssp #1`　先计算完整受体的二级结构，下面由沉积标注指定论文实际显示的五段。
8. `setattr (#1/C0:801-802,807-808,824-825,829-832,834,880-882,1022-1024) residues ss_type 0`　将正文口袋中相应残基设为沉积结构标注的环区。
9. `setattr (#1/C0:838-844,883-886) residues ss_type 1`　将正文口袋中相应残基设为沉积结构标注的螺旋。
10. `setattr (#1/C0:803-806,819-823,826-828,835-837,879,1019-1021) residues ss_type 2`　将正文口袋中相应残基设为沉积结构标注的片层。
11. `cartoon (#1/C0:801-808,819-832,834-844,879-886,1019-1024) smooth 0 suppressBackboneDisplay false`　显示与原生面板逐个 Cα 对应的五段肽链，保留真实锚点并允许同时显示主链短棒。
12. `color #1 #82916F`　卡通和受体原子统一用灰绿色。
13. `transparency #1 65 target c`　仅淡化卡通，近处的共价原子棒保持清楚。
14. `show #1/C0:804-805,821@N,CA,C,O atoms`　显出 Tyr847–Tyr848 和 Thr864 的局部主链和羰基。
15. `show #1/C0:803@NE atoms`　显示 Arg846 的原始伪键端点。
16. `show #1/C0:804,1021@CB atoms`　显示 Tyr847、Trp1064 的原始伪键端点。
17. `show #1/C0:881@CG2 atoms`　显示 Thr924 的原始伪键端点。
18. `style #1 stick`　用共价键显示参与主链碰撞的肽段。
19. `size #1 stickRadius 0.13`　主链棒保持纤细并能接回卡通。
20. `size #13,14 stickRadius 0.105`　含碰撞端点的侧链与其余可选侧链共用 0.105 Å 棒半径。
21. `transparency (#1/C0:803@NE | #1/C0:804,1021@CB | #1/C0:881@CG2) 100 target a`　用 #13 的可切换侧链绘制这四个端点。#1 的原子仍供应伪键。
22. `show #1,3,13,15 models`　显示受体、参考 FAD、含碰撞原子的侧链和实验密度的三角细棒网。
23. `hide #2 models`　只用一份网显示实验密度；完整地图及其原生线框仍可单独切换。
24. `hide #4-12,14 models`　先关闭各预测、原整组和拆分后的碰撞标记及其余口袋侧链。
25. `lighting model #15 directional true shadows false multiShadow false depthCue false`　消除密度细网自身的阴影和远近褪色，配体与蛋白继续使用立体柔光。
26. `transparency #15 18 target ab`　细网保留 82% 不透明度，让前后交错处仍能辨认配体。
27. `show #3 atoms`　显示全部 53 个参考 FAD 重原子。
28. `style #3 stick`　参考配体采用棒状。
29. `size #3 stickRadius 0.18`　将参考 FAD 棒半径设为 0.18 Å，便于沿青色构象辨认其走向。
30. `color #3 #279D98`　参考 FAD 用青绿色。
31. `camera ortho`　使用正交相机，后方结构和前方结构保持相同尺度。
32. `view matrix camera -0.776139542,0.0198986728,0.630247137,148.501737,0.0601114482,0.997284828,0.0425392293,105.452864,-0.627689433,0.0709014461,-0.775228328,73.7278421`　使用正文所列四个构象共同确定的 PCA 视角与中心。
33. `zoom pixelSize 0.03396928663`　按 PPT 原生投影对应的物理视野设定比例，三个面板共用此值。
34. `cofr #3`　将后续交互旋转中心放在参考 FAD。
35. `show #6 models`　打开 Emap2lig-Build 的本例原排名首位。
36. `show #6 atoms`　显示该构象全部重原子。
37. `style #6 stick`　预测构象使用棒状。
38. `size #6 stickRadius 0.24`　调粗预测构象，使其与较细参考构象可区分。
39. `color #6 #94669C`　沿用正文该方法的颜色。
40. `show #9-12 models`　分别打开侧链与主链的红点及对应两组伪键。
41. `wait 3`　等待密度、原子、伪键与透明卡通完成刷新。

Models 面板中，#9/#10 是侧链/主链红点，#11/#12 是对应红虚线。#13 为四条发生侧链碰撞的侧链，#14 为其余旧口袋侧链。#7 保留旧整组 14 对的材料，可单独检查。

## 调整实验密度

关闭 #15 并打开 #2 可查看完整地图的原生等值线框。修改 #2 的阈值或显示范围后，需从新等值面重新生成 #15 才会更新细棒网。下面整行恢复本图采用的阈值和范围；自定阈值时，先替换 level 后的数值。

```text
close #15; show #2 models; volume #2 style mesh level 0.2613414526 step 1 squareMesh false meshLighting false surfaceSmoothing false subdivideSurface false color #BDC4CA; volume zone #2 nearAtoms #3 range 2 newMap false; transparency #2 0 target s; wait 2; marker fromMesh #2.1 edgeRadius 0.043 color #969FA6 markers #15; rename #15 Density_mesh_edges; lighting model #15 directional true shadows false multiShadow false depthCue false; transparency #15 18 target ab; hide #2 models; show #15 models
```
