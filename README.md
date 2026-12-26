# Pivot 09 | 桌面检视灯
原创工业造型练习。sample.blend 保存青色主图场景，F12 可渲染。hero.png 和 variant.png 为 1280 × 1440，coatings.png 为 1600 × 900，左青右橙。Cycles 24 采样、降噪、AgX，场景单位每 BU 50 mm。无外部素材。

[下载可编辑工程](sample.blend) · [验证记录](verify.log)

| 默认姿态 · 9 槽 | 改参 · 6 槽 |
|---|---|
| ![青色](hero.png) | ![橙色](variant.png) |

![粉末涂层对比](coatings.png)

## 编辑与实测
- 选中 TILT • rotate X，修改 X 旋转。约束 ±0.65 rad。主图 0.26 rad（14.90°），对照 −0.31 rad（−17.76°）。支架固定，灯头及刀具同步转动。
- 在大纲视图选隐藏的 Tool • vent pitch，修改 Vent count 阵列数量。沿局部 Y 间距 0.21 BU。9 改为 6，Housing 求值面数 5123 → 3800。保留布尔差集、倒角与加权法线。刀具起点固定，数量减少后槽群偏向灯面。
- Housing 与底座共用 01 / Powder • Lagoon。在着色器编辑器调整 Principled BSDF 线性 RGB (0.045, 0.26, 0.29) → (0.86, 0.32, 0.045)，粗糙度 0.39 → 0.55，金属度 0.38。Noise Texture Scale 195 → 95，接 Bump 高度，强度 0.24，距离 0.003。默认生成坐标，颗粒随物体尺寸变化。

## 复现
本机 Blender 5.0.0 a37564c4df7a。PowerShell 在本目录运行，$b 指向 blender.exe。第一行会重建主文件，可跳过。
~~~
& $b -b --factory-startup --python-exit-code 1 -P build.py
& $b -b sample.blend --python-exit-code 1 -P render.py
New-Item -ItemType Directory -Force check
Copy-Item sample.blend check
& $b -b check/sample.blend --python-exit-code 1 -P render.py
~~~
仅将 blend 复制到 check 子目录重开，外部路径 []，链接库 0。详见 verify.log。CUDA GPU 渲染成功，HIP 初始化警告未影响输出。render.py 根据场景所在路径是否包含小写 check 选择对照模式，改参和球体仅在内存生成，不覆盖主文件。只验证此版本和上述两组状态。用于展示硬表面、转轴和涂层，未做工程装配、热学或配光验证，发光面为视觉模拟。

公开副本已移除本机路径。若要重建，请使用单独的空目录，避免覆盖已有文件。渲染脚本在 CUDA 环境验证。
