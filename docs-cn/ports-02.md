# comfyui\_haigc\_toolkit · 接线图册

[返回节点索引](../README.md#catalog)　·　[上一页](ports-01.md)　·　[下一页](ports-03.md)

| 节点接线图 | 工作流 class_type | 必填 / 可选 | 输出类型 |
|:---|:---|---:|:---|
| [批量视频保存 💾](#node-11) | `HAIGC_VideoBatchWriter` | 8 / 4 | `STRING` · `INT` |
| [无限循环 ♾️](#node-12) | `HAIGC_VideoSeamlessLoop` | 5 / 0 | `IMAGE` · `INT` · `FLOAT` |
| [淡入淡出 🌅](#node-13) | `HAIGC_VideoFade` | 4 / 0 | `IMAGE` · `INT` · `FLOAT` |
| [画中画 📺](#node-14) | `HAIGC_VideoPiP` | 10 / 0 | `IMAGE` · `INT` · `FLOAT` |
| [画面裁切 ✂️](#node-15) | `HAIGC_VideoCrop` | 6 / 0 | `IMAGE` · `INT` · `FLOAT` |
| [蒙版功能 🎭](#node-16) | `HAIGC_VideoMask` | 29 / 2 | `IMAGE` · `INT` · `FLOAT` |
| [视频保存 💾](#node-17) | `HAIGC_VideoWriter` | 7 / 4 | `IMAGE` · `AUDIO` · `HAIGC_VIDEOINFO` … |
| [视频信息解析器 🔍](#node-18) | `HAIGC_VideoInfoParser` | 1 / 0 | `INT` · `FLOAT` |
| [视频信息预览 📝](#node-19) | `HAIGC_VideoInfoPreview` | 1 / 0 | `HAIGC_VIDEOINFO` |
| [视频倒放 🔄](#node-20) | `HAIGC_VideoReverse` | 2 / 0 | `IMAGE` · `INT` · `FLOAT` |

<a name="node-11"></a>

### 批量视频保存 💾

工作流标识 `HAIGC_VideoBatchWriter`　·　菜单 `HAIGC工具集/视频剪辑`

```mermaid
flowchart LR
    N["批量视频保存"]
    A["视频1 · IMAGE<br/>视频帧率 · FLOAT<br/>输出目录 · STRING<br/>文件名前缀 · STRING<br/>另有 4 项"] -->|必填| N
    B["视频2 · IMAGE<br/>视频3 · IMAGE<br/>视频4 · IMAGE<br/>视频5 · IMAGE"] -->|可选| N
    N -->|输出| Z["保存路径 · STRING<br/>文件列表 · STRING<br/>成功数量 · INT<br/>报告 · STRING"]
    style N fill:#ede9fe,stroke:#8b5cf6,color:#4c1d95
    style A fill:#e0f2fe,stroke:#0284c7,color:#0c4a6e
    style B fill:#fef3c7,stroke:#d97706,color:#78350f
    style Z fill:#ccfbf1,stroke:#0d9488,color:#134e4a
```

| 方向 | 端口或参数 | 数据类型 | 说明或取值 |
|:---|:---|:---|:---|
| 必填 | `视频1` | `IMAGE` | 图像批次 |
| 必填 | `视频帧率` | `FLOAT` | 1.0 ～ 120.0 |
| 必填 | `输出目录` | `STRING` | 文本 |
| 必填 | `文件名前缀` | `STRING` | 文本 |
| 必填 | `视频编码` | `COMBO` | 下拉选项 |
| 必填 | `视频质量` | `COMBO` | 下拉选项 |
| 必填 | `输出格式` | `COMBO` | 下拉选项 |
| 必填 | `自动添加时间戳` | `COMBO` | 下拉选项 |
| 可选 | `视频2` | `IMAGE` | 图像批次 |
| 可选 | `视频3` | `IMAGE` | 图像批次 |
| 可选 | `视频4` | `IMAGE` | 图像批次 |
| 可选 | `视频5` | `IMAGE` | 图像批次 |
| 输出 1 | `保存路径` | `STRING` | 文本 |
| 输出 2 | `文件列表` | `STRING` | 文本 |
| 输出 3 | `成功数量` | `INT` | 整数 |
| 输出 4 | `报告` | `STRING` | 文本 |

可作为工作流执行终点。

<a name="node-12"></a>

### 无限循环 ♾️

工作流标识 `HAIGC_VideoSeamlessLoop`　·　菜单 `HAIGC工具集/视频剪辑`

```mermaid
flowchart LR
    N["无限循环"]
    A["images · IMAGE<br/>视频帧率 · FLOAT<br/>过渡时长 · FLOAT<br/>过渡模式 · COMBO<br/>另有 1 项"] -->|必填| N
    N -->|输出| Z["视频 · IMAGE<br/>输出帧数 · INT<br/>输出时长 · FLOAT"]
    style N fill:#ede9fe,stroke:#8b5cf6,color:#4c1d95
    style A fill:#e0f2fe,stroke:#0284c7,color:#0c4a6e
    style Z fill:#ccfbf1,stroke:#0d9488,color:#134e4a
```

| 方向 | 端口或参数 | 数据类型 | 说明或取值 |
|:---|:---|:---|:---|
| 必填 | `images` | `IMAGE` | 图像批次 |
| 必填 | `视频帧率` | `FLOAT` | 1.0 ～ 120.0 |
| 必填 | `过渡时长` | `FLOAT` | 0.1 ～ 5.0 |
| 必填 | `过渡模式` | `COMBO` | 下拉选项 |
| 必填 | `循环次数` | `INT` | 1 ～ 20 |
| 输出 1 | `视频` | `IMAGE` | 图像批次 |
| 输出 2 | `输出帧数` | `INT` | 整数 |
| 输出 3 | `输出时长` | `FLOAT` | 浮点数 |

<a name="node-13"></a>

### 淡入淡出 🌅

工作流标识 `HAIGC_VideoFade`　·　菜单 `HAIGC工具集/视频剪辑`

```mermaid
flowchart LR
    N["淡入淡出"]
    A["images · IMAGE<br/>视频帧率 · FLOAT<br/>淡入时长 · FLOAT<br/>淡出时长 · FLOAT"] -->|必填| N
    N -->|输出| Z["视频 · IMAGE<br/>输出帧数 · INT<br/>输出时长 · FLOAT"]
    style N fill:#ede9fe,stroke:#8b5cf6,color:#4c1d95
    style A fill:#e0f2fe,stroke:#0284c7,color:#0c4a6e
    style Z fill:#ccfbf1,stroke:#0d9488,color:#134e4a
```

| 方向 | 端口或参数 | 数据类型 | 说明或取值 |
|:---|:---|:---|:---|
| 必填 | `images` | `IMAGE` | 图像批次 |
| 必填 | `视频帧率` | `FLOAT` | 1.0 ～ 120.0 |
| 必填 | `淡入时长` | `FLOAT` | 0.0 ～ 10.0 |
| 必填 | `淡出时长` | `FLOAT` | 0.0 ～ 10.0 |
| 输出 1 | `视频` | `IMAGE` | 图像批次 |
| 输出 2 | `输出帧数` | `INT` | 整数 |
| 输出 3 | `输出时长` | `FLOAT` | 浮点数 |

<a name="node-14"></a>

### 画中画 📺

工作流标识 `HAIGC_VideoPiP`　·　菜单 `HAIGC工具集/视频剪辑`

```mermaid
flowchart LR
    N["画中画"]
    A["主视频 · IMAGE<br/>副视频 · IMAGE<br/>视频帧率 · FLOAT<br/>副画面位置 · COMBO<br/>另有 6 项"] -->|必填| N
    N -->|输出| Z["视频 · IMAGE<br/>输出帧数 · INT<br/>输出时长 · FLOAT"]
    style N fill:#ede9fe,stroke:#8b5cf6,color:#4c1d95
    style A fill:#e0f2fe,stroke:#0284c7,color:#0c4a6e
    style Z fill:#ccfbf1,stroke:#0d9488,color:#134e4a
```

| 方向 | 端口或参数 | 数据类型 | 说明或取值 |
|:---|:---|:---|:---|
| 必填 | `主视频` | `IMAGE` | 图像批次 |
| 必填 | `副视频` | `IMAGE` | 图像批次 |
| 必填 | `视频帧率` | `FLOAT` | 1.0 ～ 120.0 |
| 必填 | `副画面位置` | `COMBO` | 下拉选项 |
| 必填 | `副画面大小` | `FLOAT` | 0.1 ～ 0.8 |
| 必填 | `边距` | `INT` | 0 ～ 200 |
| 必填 | `副画面不透明度` | `FLOAT` | 0.0 ～ 1.0 |
| 必填 | `添加边框` | `COMBO` | 下拉选项 |
| 必填 | `边框颜色` | `COMBO` | 下拉选项 |
| 必填 | `边框宽度` | `INT` | 1 ～ 20 |
| 输出 1 | `视频` | `IMAGE` | 图像批次 |
| 输出 2 | `输出帧数` | `INT` | 整数 |
| 输出 3 | `输出时长` | `FLOAT` | 浮点数 |

<a name="node-15"></a>

### 画面裁切 ✂️

工作流标识 `HAIGC_VideoCrop`　·　菜单 `HAIGC工具集/视频剪辑`

```mermaid
flowchart LR
    N["画面裁切"]
    A["images · IMAGE<br/>视频帧率 · FLOAT<br/>裁切X坐标 · INT<br/>裁切Y坐标 · INT<br/>另有 2 项"] -->|必填| N
    N -->|输出| Z["视频 · IMAGE<br/>输出帧数 · INT<br/>输出时长 · FLOAT"]
    style N fill:#ede9fe,stroke:#8b5cf6,color:#4c1d95
    style A fill:#e0f2fe,stroke:#0284c7,color:#0c4a6e
    style Z fill:#ccfbf1,stroke:#0d9488,color:#134e4a
```

| 方向 | 端口或参数 | 数据类型 | 说明或取值 |
|:---|:---|:---|:---|
| 必填 | `images` | `IMAGE` | 图像批次 |
| 必填 | `视频帧率` | `FLOAT` | 1.0 ～ 120.0 |
| 必填 | `裁切X坐标` | `INT` | 0 ～ 10000 |
| 必填 | `裁切Y坐标` | `INT` | 0 ～ 10000 |
| 必填 | `裁切宽度` | `INT` | 1 ～ 10000 |
| 必填 | `裁切高度` | `INT` | 1 ～ 10000 |
| 输出 1 | `视频` | `IMAGE` | 图像批次 |
| 输出 2 | `输出帧数` | `INT` | 整数 |
| 输出 3 | `输出时长` | `FLOAT` | 浮点数 |

<a name="node-16"></a>

### 蒙版功能 🎭

工作流标识 `HAIGC_VideoMask`　·　菜单 `HAIGC工具集/视频剪辑`

```mermaid
flowchart LR
    N["蒙版功能"]
    A["video1 · IMAGE<br/>视频帧率 · FLOAT<br/>多视频模式 · COMBO<br/>蒙版类型 · COMBO<br/>另有 25 项"] -->|必填| N
    B["video2 · IMAGE<br/>video3 · IMAGE"] -->|可选| N
    N -->|输出| Z["视频 · IMAGE<br/>输出帧数 · INT<br/>输出时长 · FLOAT"]
    style N fill:#ede9fe,stroke:#8b5cf6,color:#4c1d95
    style A fill:#e0f2fe,stroke:#0284c7,color:#0c4a6e
    style B fill:#fef3c7,stroke:#d97706,color:#78350f
    style Z fill:#ccfbf1,stroke:#0d9488,color:#134e4a
```

| 方向 | 端口或参数 | 数据类型 | 说明或取值 |
|:---|:---|:---|:---|
| 必填 | `video1` | `IMAGE` | 图像批次 |
| 必填 | `视频帧率` | `FLOAT` | 1.0 ～ 120.0 |
| 必填 | `多视频模式` | `COMBO` | 下拉选项 |
| 必填 | `蒙版类型` | `COMBO` | 下拉选项 |
| 必填 | `蒙版模式` | `COMBO` | 下拉选项 |
| 必填 | `起始中心X` | `FLOAT` | -0.5 ～ 1.5 |
| 必填 | `起始中心Y` | `FLOAT` | -0.5 ～ 1.5 |
| 必填 | `结束中心X` | `FLOAT` | -0.5 ～ 1.5 |
| 必填 | `结束中心Y` | `FLOAT` | -0.5 ～ 1.5 |
| 必填 | `起始宽度` | `FLOAT` | 0.0 ～ 2.0 |
| 必填 | `起始高度` | `FLOAT` | 0.0 ～ 2.0 |
| 必填 | `结束宽度` | `FLOAT` | 0.0 ～ 2.0 |
| 必填 | `结束高度` | `FLOAT` | 0.0 ～ 2.0 |
| 必填 | `起始旋转角度` | `FLOAT` | -360.0 ～ 360.0 |
| 必填 | `结束旋转角度` | `FLOAT` | -360.0 ～ 360.0 |
| 必填 | `羽化` | `INT` | 0 ～ 200 |
| 必填 | `不透明度` | `FLOAT` | 0.0 ～ 1.0 |
| 必填 | `启用动画` | `COMBO` | 下拉选项 |
| 必填 | `缓动方式` | `COMBO` | 下拉选项 |
| 必填 | `星形角数` | `INT` | 3 ～ 12 |
| 必填 | `条纹数量` | `INT` | 2 ～ 50 |
| 必填 | `填充颜色R` | `FLOAT` | 0.0 ～ 1.0 |
| 必填 | `填充颜色G` | `FLOAT` | 0.0 ～ 1.0 |
| 必填 | `填充颜色B` | `FLOAT` | 0.0 ～ 1.0 |
| 必填 | `叠加方式` | `COMBO` | 下拉选项 |
| 必填 | `video2权重` | `FLOAT` | 0.0 ～ 1.0 |
| 必填 | `video3权重` | `FLOAT` | 0.0 ～ 1.0 |
| 必填 | `拼接方向` | `COMBO` | 下拉选项 |
| 必填 | `拼接间隔` | `INT` | 0 ～ 50 |
| 可选 | `video2` | `IMAGE` | 图像批次 |
| 可选 | `video3` | `IMAGE` | 图像批次 |
| 输出 1 | `视频` | `IMAGE` | 图像批次 |
| 输出 2 | `输出帧数` | `INT` | 整数 |
| 输出 3 | `输出时长` | `FLOAT` | 浮点数 |

<a name="node-17"></a>

### 视频保存 💾

工作流标识 `HAIGC_VideoWriter`　·　菜单 `HAIGC工具集/视频剪辑`

```mermaid
flowchart LR
    N["视频保存"]
    A["images · IMAGE<br/>视频帧率 · FLOAT<br/>输出路径 · STRING<br/>视频编码 · COMBO<br/>另有 3 项"] -->|必填| N
    B["音频 · AUDIO<br/>视频信息 · HAIGC_VIDEOINFO<br/>自定义比特率_Kbps · FLOAT<br/>音频比特率_Kbps · FLOAT"] -->|可选| N
    N -->|输出| Z["视频 · IMAGE<br/>音频 · AUDIO<br/>视频信息 · HAIGC_VIDEOINFO<br/>文件路径 · STRING<br/>另有 2 项"]
    style N fill:#ede9fe,stroke:#8b5cf6,color:#4c1d95
    style A fill:#e0f2fe,stroke:#0284c7,color:#0c4a6e
    style B fill:#fef3c7,stroke:#d97706,color:#78350f
    style Z fill:#ccfbf1,stroke:#0d9488,color:#134e4a
```

| 方向 | 端口或参数 | 数据类型 | 说明或取值 |
|:---|:---|:---|:---|
| 必填 | `images` | `IMAGE` | 图像批次 |
| 必填 | `视频帧率` | `FLOAT` | 1.0 ～ 120.0 |
| 必填 | `输出路径` | `STRING` | 文本 |
| 必填 | `视频编码` | `COMBO` | 下拉选项 |
| 必填 | `视频质量` | `COMBO` | 下拉选项 |
| 必填 | `输出格式` | `COMBO` | 下拉选项 |
| 必填 | `自动添加时间戳` | `COMBO` | 下拉选项 |
| 可选 | `音频` | `AUDIO` | 音频 |
| 可选 | `视频信息` | `HAIGC_VIDEOINFO` | — |
| 可选 | `自定义比特率_Kbps` | `FLOAT` | 0.0 ～ 200000.0 |
| 可选 | `音频比特率_Kbps` | `FLOAT` | 0.0 ～ 512.0 |
| 输出 1 | `视频` | `IMAGE` | 图像批次 |
| 输出 2 | `音频` | `AUDIO` | 音频 |
| 输出 3 | `视频信息` | `HAIGC_VIDEOINFO` | — |
| 输出 4 | `文件路径` | `STRING` | 文本 |
| 输出 5 | `总帧数` | `INT` | 整数 |
| 输出 6 | `视频时长` | `FLOAT` | 浮点数 |

可作为工作流执行终点。

<a name="node-18"></a>

### 视频信息解析器 🔍

工作流标识 `HAIGC_VideoInfoParser`　·　菜单 `HAIGC工具集/视频剪辑`

```mermaid
flowchart LR
    N["视频信息解析器"]
    A["video_info · HAIGC_VIDEOINFO"] -->|必填| N
    N -->|输出| Z["宽度 · INT<br/>高度 · INT<br/>帧率 · FLOAT<br/>帧数 · INT<br/>另有 1 项"]
    style N fill:#ede9fe,stroke:#8b5cf6,color:#4c1d95
    style A fill:#e0f2fe,stroke:#0284c7,color:#0c4a6e
    style Z fill:#ccfbf1,stroke:#0d9488,color:#134e4a
```

| 方向 | 端口或参数 | 数据类型 | 说明或取值 |
|:---|:---|:---|:---|
| 必填 | `video_info` | `HAIGC_VIDEOINFO` | — |
| 输出 1 | `宽度` | `INT` | 整数 |
| 输出 2 | `高度` | `INT` | 整数 |
| 输出 3 | `帧率` | `FLOAT` | 浮点数 |
| 输出 4 | `帧数` | `INT` | 整数 |
| 输出 5 | `时长` | `FLOAT` | 浮点数 |

<a name="node-19"></a>

### 视频信息预览 📝

工作流标识 `HAIGC_VideoInfoPreview`　·　菜单 `HAIGC工具集/视频剪辑`

```mermaid
flowchart LR
    N["视频信息预览"]
    A["video_info · HAIGC_VIDEOINFO"] -->|必填| N
    N -->|输出| Z["video_info · HAIGC_VIDEOINFO"]
    style N fill:#ede9fe,stroke:#8b5cf6,color:#4c1d95
    style A fill:#e0f2fe,stroke:#0284c7,color:#0c4a6e
    style Z fill:#ccfbf1,stroke:#0d9488,color:#134e4a
```

| 方向 | 端口或参数 | 数据类型 | 说明或取值 |
|:---|:---|:---|:---|
| 必填 | `video_info` | `HAIGC_VIDEOINFO` | — |
| 输出 1 | `video_info` | `HAIGC_VIDEOINFO` | — |

可作为工作流执行终点。

<a name="node-20"></a>

### 视频倒放 🔄

工作流标识 `HAIGC_VideoReverse`　·　菜单 `HAIGC工具集/视频剪辑`

```mermaid
flowchart LR
    N["视频倒放"]
    A["images · IMAGE<br/>视频帧率 · FLOAT"] -->|必填| N
    N -->|输出| Z["视频 · IMAGE<br/>输出帧数 · INT<br/>输出时长 · FLOAT"]
    style N fill:#ede9fe,stroke:#8b5cf6,color:#4c1d95
    style A fill:#e0f2fe,stroke:#0284c7,color:#0c4a6e
    style Z fill:#ccfbf1,stroke:#0d9488,color:#134e4a
```

| 方向 | 端口或参数 | 数据类型 | 说明或取值 |
|:---|:---|:---|:---|
| 必填 | `images` | `IMAGE` | 图像批次 |
| 必填 | `视频帧率` | `FLOAT` | 1.0 ～ 120.0 |
| 输出 1 | `视频` | `IMAGE` | 图像批次 |
| 输出 2 | `输出帧数` | `INT` | 整数 |
| 输出 3 | `输出时长` | `FLOAT` | 浮点数 |

[返回节点索引](../README.md#catalog)　·　[上一页](ports-01.md)　·　[下一页](ports-03.md)
