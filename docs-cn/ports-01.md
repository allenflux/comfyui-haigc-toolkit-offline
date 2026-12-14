# comfyui\_haigc\_toolkit · 接线图册

[返回节点索引](../README.md#catalog)　·　[下一页](ports-02.md)

| 节点接线图 | 工作流 class_type | 必填 / 可选 | 输出类型 |
|:---|:---|---:|:---|
| [图像批次复制 🔄](#node-1) | `HAIGC_ImageBatchDuplicate` | 3 / 1 | `IMAGE` · `AUDIO` · `INT` |
| [图片批次累积 📦](#node-2) | `HAIGC_ImageAccumulator` | 4 / 1 | `IMAGE` · `INT` |
| [关键帧动画 🎬](#node-3) | `HAIGC_VideoKeyframe` | 12 / 0 | `IMAGE` · `INT` · `FLOAT` |
| [分镜识别 🎯](#node-4) | `HAIGC_VideoSceneDetect` | 5 / 1 | `IMAGE` · `STRING` · `INT` |
| [分镜转接 🎬](#node-5) | `HAIGC_VideoSceneSplitter` | 7 / 0 | `IMAGE` |
| [分镜音视频裁剪 🎧](#node-6) | `HAIGC_VideoSceneAVSplit` | 4 / 0 | `IMAGE` · `AUDIO` · `STRING` |
| [加载音频(结束时间) 🎵](#node-7) | `HAIGC_LoadAudioEnd` | 2 / 0 | `AUDIO` · `FLOAT` |
| [加载音频(起始时间) 🎵](#node-8) | `HAIGC_LoadAudioStart` | 2 / 0 | `AUDIO` · `FLOAT` |
| [卡点效果 💥](#node-9) | `HAIGC_VideoBeat` | 6 / 0 | `IMAGE` · `INT` · `FLOAT` |
| [图片插入视频 🖼️](#node-10) | `HAIGC_VideoImageInsert` | 5 / 0 | `IMAGE` · `INT` · `FLOAT` |

<a name="node-1"></a>

### 图像批次复制 🔄

工作流标识 `HAIGC_ImageBatchDuplicate`　·　菜单 `HAIGC工具集/图片处理`

```mermaid
flowchart LR
    N["图像批次复制"]
    A["images · IMAGE<br/>复制次数 · INT<br/>复制模式 · COMBO"] -->|必填| N
    B["audio · AUDIO"] -->|可选| N
    N -->|输出| Z["图像批次 · IMAGE<br/>音频 · AUDIO<br/>原始数量 · INT<br/>输出数量 · INT"]
    style N fill:#ede9fe,stroke:#8b5cf6,color:#4c1d95
    style A fill:#e0f2fe,stroke:#0284c7,color:#0c4a6e
    style B fill:#fef3c7,stroke:#d97706,color:#78350f
    style Z fill:#ccfbf1,stroke:#0d9488,color:#134e4a
```

| 方向 | 端口或参数 | 数据类型 | 说明或取值 |
|:---|:---|:---|:---|
| 必填 | `images` | `IMAGE` | 图像批次 |
| 必填 | `复制次数` | `INT` | 0 ～ 100 |
| 必填 | `复制模式` | `COMBO` | 下拉选项 |
| 可选 | `audio` | `AUDIO` | 音频 |
| 输出 1 | `图像批次` | `IMAGE` | 图像批次 |
| 输出 2 | `音频` | `AUDIO` | 音频 |
| 输出 3 | `原始数量` | `INT` | 整数 |
| 输出 4 | `输出数量` | `INT` | 整数 |

<a name="node-2"></a>

### 图片批次累积 📦

工作流标识 `HAIGC_ImageAccumulator`　·　菜单 `HAIGC工具集/图片处理`

```mermaid
flowchart LR
    N["图片批次累积"]
    A["批次重复次数 · INT<br/>最大累积数量 · INT<br/>触发输出 · BOOLEAN<br/>清空缓存 · BOOLEAN"] -->|必填| N
    B["images · IMAGE"] -->|可选| N
    N -->|输出| Z["图像批次 · IMAGE<br/>累积数量 · INT<br/>总帧数 · INT"]
    style N fill:#ede9fe,stroke:#8b5cf6,color:#4c1d95
    style A fill:#e0f2fe,stroke:#0284c7,color:#0c4a6e
    style B fill:#fef3c7,stroke:#d97706,color:#78350f
    style Z fill:#ccfbf1,stroke:#0d9488,color:#134e4a
```

| 方向 | 端口或参数 | 数据类型 | 说明或取值 |
|:---|:---|:---|:---|
| 必填 | `批次重复次数` | `INT` | 1 ～ 100 |
| 必填 | `最大累积数量` | `INT` | 1 ～ 10000 |
| 必填 | `触发输出` | `BOOLEAN` | 布尔值 |
| 必填 | `清空缓存` | `BOOLEAN` | 布尔值 |
| 可选 | `images` | `IMAGE` | 图像批次 |
| 输出 1 | `图像批次` | `IMAGE` | 图像批次 |
| 输出 2 | `累积数量` | `INT` | 整数 |
| 输出 3 | `总帧数` | `INT` | 整数 |

<a name="node-3"></a>

### 关键帧动画 🎬

工作流标识 `HAIGC_VideoKeyframe`　·　菜单 `HAIGC工具集/视频剪辑`

```mermaid
flowchart LR
    N["关键帧动画"]
    A["images · IMAGE<br/>视频帧率 · FLOAT<br/>动画类型 · COMBO<br/>起始X · FLOAT<br/>另有 8 项"] -->|必填| N
    N -->|输出| Z["视频 · IMAGE<br/>输出帧数 · INT<br/>输出时长 · FLOAT"]
    style N fill:#ede9fe,stroke:#8b5cf6,color:#4c1d95
    style A fill:#e0f2fe,stroke:#0284c7,color:#0c4a6e
    style Z fill:#ccfbf1,stroke:#0d9488,color:#134e4a
```

| 方向 | 端口或参数 | 数据类型 | 说明或取值 |
|:---|:---|:---|:---|
| 必填 | `images` | `IMAGE` | 图像批次 |
| 必填 | `视频帧率` | `FLOAT` | 1.0 ～ 120.0 |
| 必填 | `动画类型` | `COMBO` | 下拉选项 |
| 必填 | `起始X` | `FLOAT` | -1.0 ～ 1.0 |
| 必填 | `结束X` | `FLOAT` | -1.0 ～ 1.0 |
| 必填 | `起始Y` | `FLOAT` | -1.0 ～ 1.0 |
| 必填 | `结束Y` | `FLOAT` | -1.0 ～ 1.0 |
| 必填 | `起始缩放` | `FLOAT` | 0.1 ～ 3.0 |
| 必填 | `结束缩放` | `FLOAT` | 0.1 ～ 3.0 |
| 必填 | `起始透明度` | `FLOAT` | 0.0 ～ 1.0 |
| 必填 | `结束透明度` | `FLOAT` | 0.0 ～ 1.0 |
| 必填 | `缓动方式` | `COMBO` | 下拉选项 |
| 输出 1 | `视频` | `IMAGE` | 图像批次 |
| 输出 2 | `输出帧数` | `INT` | 整数 |
| 输出 3 | `输出时长` | `FLOAT` | 浮点数 |

<a name="node-4"></a>

### 分镜识别 🎯

工作流标识 `HAIGC_VideoSceneDetect`　·　菜单 `HAIGC工具集/视频剪辑`

```mermaid
flowchart LR
    N["分镜识别"]
    A["images · IMAGE<br/>视频帧率 · FLOAT<br/>检测灵敏度 · COMBO<br/>最小场景时长 · FLOAT<br/>另有 1 项"] -->|必填| N
    B["场景索引 · INT"] -->|可选| N
    N -->|输出| Z["视频 · IMAGE<br/>场景信息 · STRING<br/>场景数量 · INT<br/>场景数据 · STRING"]
    style N fill:#ede9fe,stroke:#8b5cf6,color:#4c1d95
    style A fill:#e0f2fe,stroke:#0284c7,color:#0c4a6e
    style B fill:#fef3c7,stroke:#d97706,color:#78350f
    style Z fill:#ccfbf1,stroke:#0d9488,color:#134e4a
```

| 方向 | 端口或参数 | 数据类型 | 说明或取值 |
|:---|:---|:---|:---|
| 必填 | `images` | `IMAGE` | 图像批次 |
| 必填 | `视频帧率` | `FLOAT` | 1.0 ～ 120.0 |
| 必填 | `检测灵敏度` | `COMBO` | 下拉选项 |
| 必填 | `最小场景时长` | `FLOAT` | 0.1 ～ 10.0 |
| 必填 | `输出模式` | `COMBO` | 下拉选项 |
| 可选 | `场景索引` | `INT` | 1 ～ 100 |
| 输出 1 | `视频` | `IMAGE` | 图像批次 |
| 输出 2 | `场景信息` | `STRING` | 文本 |
| 输出 3 | `场景数量` | `INT` | 整数 |
| 输出 4 | `场景数据` | `STRING` | 文本 |

<a name="node-5"></a>

### 分镜转接 🎬

工作流标识 `HAIGC_VideoSceneSplitter`　·　菜单 `HAIGC工具集/视频剪辑`

```mermaid
flowchart LR
    N["分镜转接"]
    A["images · IMAGE<br/>场景数据 · STRING<br/>输出1场景序号 · INT<br/>输出2场景序号 · INT<br/>另有 3 项"] -->|必填| N
    N -->|输出| Z["场景1 · IMAGE<br/>场景2 · IMAGE<br/>场景3 · IMAGE<br/>场景4 · IMAGE<br/>另有 1 项"]
    style N fill:#ede9fe,stroke:#8b5cf6,color:#4c1d95
    style A fill:#e0f2fe,stroke:#0284c7,color:#0c4a6e
    style Z fill:#ccfbf1,stroke:#0d9488,color:#134e4a
```

| 方向 | 端口或参数 | 数据类型 | 说明或取值 |
|:---|:---|:---|:---|
| 必填 | `images` | `IMAGE` | 图像批次 |
| 必填 | `场景数据` | `STRING` | 文本 |
| 必填 | `输出1场景序号` | `INT` | 1 ～ 100 |
| 必填 | `输出2场景序号` | `INT` | 0 ～ 100 |
| 必填 | `输出3场景序号` | `INT` | 0 ～ 100 |
| 必填 | `输出4场景序号` | `INT` | 0 ～ 100 |
| 必填 | `输出5场景序号` | `INT` | 0 ～ 100 |
| 输出 1 | `场景1` | `IMAGE` | 图像批次 |
| 输出 2 | `场景2` | `IMAGE` | 图像批次 |
| 输出 3 | `场景3` | `IMAGE` | 图像批次 |
| 输出 4 | `场景4` | `IMAGE` | 图像批次 |
| 输出 5 | `场景5` | `IMAGE` | 图像批次 |

<a name="node-6"></a>

### 分镜音视频裁剪 🎧

工作流标识 `HAIGC_VideoSceneAVSplit`　·　菜单 `HAIGC工具集/视频剪辑`

```mermaid
flowchart LR
    N["分镜音视频裁剪"]
    A["images · IMAGE<br/>audio · AUDIO<br/>场景数据 · STRING<br/>场景序号 · INT"] -->|必填| N
    N -->|输出| Z["视频 · IMAGE<br/>音频 · AUDIO<br/>场景信息 · STRING"]
    style N fill:#ede9fe,stroke:#8b5cf6,color:#4c1d95
    style A fill:#e0f2fe,stroke:#0284c7,color:#0c4a6e
    style Z fill:#ccfbf1,stroke:#0d9488,color:#134e4a
```

| 方向 | 端口或参数 | 数据类型 | 说明或取值 |
|:---|:---|:---|:---|
| 必填 | `images` | `IMAGE` | 图像批次 |
| 必填 | `audio` | `AUDIO` | 音频 |
| 必填 | `场景数据` | `STRING` | 文本 |
| 必填 | `场景序号` | `INT` | 1 ～ 100 |
| 输出 1 | `视频` | `IMAGE` | 图像批次 |
| 输出 2 | `音频` | `AUDIO` | 音频 |
| 输出 3 | `场景信息` | `STRING` | 文本 |

<a name="node-7"></a>

### 加载音频(结束时间) 🎵

工作流标识 `HAIGC_LoadAudioEnd`　·　菜单 `HAIGC工具集/视频剪辑`

```mermaid
flowchart LR
    N["加载音频(结束时间)"]
    A["audio_file · COMBO<br/>结束时间 · FLOAT"] -->|必填| N
    N -->|输出| Z["音频 · AUDIO<br/>结束时间 · FLOAT"]
    style N fill:#ede9fe,stroke:#8b5cf6,color:#4c1d95
    style A fill:#e0f2fe,stroke:#0284c7,color:#0c4a6e
    style Z fill:#ccfbf1,stroke:#0d9488,color:#134e4a
```

| 方向 | 端口或参数 | 数据类型 | 说明或取值 |
|:---|:---|:---|:---|
| 必填 | `audio_file` | `COMBO` | 下拉选项 |
| 必填 | `结束时间` | `FLOAT` | 0 ～ 100000 |
| 输出 1 | `音频` | `AUDIO` | 音频 |
| 输出 2 | `结束时间` | `FLOAT` | 浮点数 |

<a name="node-8"></a>

### 加载音频(起始时间) 🎵

工作流标识 `HAIGC_LoadAudioStart`　·　菜单 `HAIGC工具集/视频剪辑`

```mermaid
flowchart LR
    N["加载音频(起始时间)"]
    A["audio_file · COMBO<br/>起始时间 · FLOAT"] -->|必填| N
    N -->|输出| Z["音频 · AUDIO<br/>起始时间 · FLOAT"]
    style N fill:#ede9fe,stroke:#8b5cf6,color:#4c1d95
    style A fill:#e0f2fe,stroke:#0284c7,color:#0c4a6e
    style Z fill:#ccfbf1,stroke:#0d9488,color:#134e4a
```

| 方向 | 端口或参数 | 数据类型 | 说明或取值 |
|:---|:---|:---|:---|
| 必填 | `audio_file` | `COMBO` | 下拉选项 |
| 必填 | `起始时间` | `FLOAT` | 0 ～ 100000 |
| 输出 1 | `音频` | `AUDIO` | 音频 |
| 输出 2 | `起始时间` | `FLOAT` | 浮点数 |

<a name="node-9"></a>

### 卡点效果 💥

工作流标识 `HAIGC_VideoBeat`　·　菜单 `HAIGC工具集/视频剪辑`

```mermaid
flowchart LR
    N["卡点效果"]
    A["images · IMAGE<br/>视频帧率 · FLOAT<br/>卡点效果 · COMBO<br/>卡点间隔 · FLOAT<br/>另有 2 项"] -->|必填| N
    N -->|输出| Z["视频 · IMAGE<br/>输出帧数 · INT<br/>输出时长 · FLOAT"]
    style N fill:#ede9fe,stroke:#8b5cf6,color:#4c1d95
    style A fill:#e0f2fe,stroke:#0284c7,color:#0c4a6e
    style Z fill:#ccfbf1,stroke:#0d9488,color:#134e4a
```

| 方向 | 端口或参数 | 数据类型 | 说明或取值 |
|:---|:---|:---|:---|
| 必填 | `images` | `IMAGE` | 图像批次 |
| 必填 | `视频帧率` | `FLOAT` | 1.0 ～ 120.0 |
| 必填 | `卡点效果` | `COMBO` | 下拉选项 |
| 必填 | `卡点间隔` | `FLOAT` | 0.1 ～ 5.0 |
| 必填 | `效果强度` | `FLOAT` | 0.1 ～ 3.0 |
| 必填 | `效果时长` | `FLOAT` | 0.03 ～ 3.0 |
| 输出 1 | `视频` | `IMAGE` | 图像批次 |
| 输出 2 | `输出帧数` | `INT` | 整数 |
| 输出 3 | `输出时长` | `FLOAT` | 浮点数 |

<a name="node-10"></a>

### 图片插入视频 🖼️

工作流标识 `HAIGC_VideoImageInsert`　·　菜单 `HAIGC工具集/视频剪辑`

```mermaid
flowchart LR
    N["图片插入视频"]
    A["视频 · IMAGE<br/>插入图片 · IMAGE<br/>视频帧率 · FLOAT<br/>插入时间 · FLOAT<br/>另有 1 项"] -->|必填| N
    N -->|输出| Z["视频 · IMAGE<br/>输出帧数 · INT<br/>输出时长 · FLOAT"]
    style N fill:#ede9fe,stroke:#8b5cf6,color:#4c1d95
    style A fill:#e0f2fe,stroke:#0284c7,color:#0c4a6e
    style Z fill:#ccfbf1,stroke:#0d9488,color:#134e4a
```

| 方向 | 端口或参数 | 数据类型 | 说明或取值 |
|:---|:---|:---|:---|
| 必填 | `视频` | `IMAGE` | 图像批次 |
| 必填 | `插入图片` | `IMAGE` | 图像批次 |
| 必填 | `视频帧率` | `FLOAT` | 1.0 ～ 120.0 |
| 必填 | `插入时间` | `FLOAT` | 0.0 ～ 3600.0 |
| 必填 | `插入时长` | `FLOAT` | 0.01 ～ 3600.0 |
| 输出 1 | `视频` | `IMAGE` | 图像批次 |
| 输出 2 | `输出帧数` | `INT` | 整数 |
| 输出 3 | `输出时长` | `FLOAT` | 浮点数 |

[返回节点索引](../README.md#catalog)　·　[下一页](ports-02.md)
