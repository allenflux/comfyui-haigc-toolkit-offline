# comfyui\_haigc\_toolkit · 接线图册

[返回节点索引](../README.md#catalog)　·　[上一页](ports-02.md)　·　[下一页](ports-04.md)

| 节点接线图 | 工作流 class_type | 必填 / 可选 | 输出类型 |
|:---|:---|---:|:---|
| [视频剪辑预览 🎬](#node-21) | `HAIGC_VideoPreview` | 4 / 3 | `IMAGE` · `AUDIO` · `HAIGC_VIDEOINFO` … |
| [视频加载器 📂](#node-22) | `HAIGC_VideoLoader` | 5 / 3 | `IMAGE` · `AUDIO` · `HAIGC_VIDEOINFO` |
| [视频变速 🎬](#node-23) | `HAIGC_VideoSpeed` | 6 / 0 | `IMAGE` · `INT` · `FLOAT` |
| [视频循环 🔁](#node-24) | `HAIGC_VideoLoop` | 3 / 0 | `IMAGE` · `INT` · `FLOAT` |
| [视频截取 ✂️](#node-25) | `HAIGC_VideoTrim` | 7 / 1 | `IMAGE` · `AUDIO` · `INT` … |
| [视频拼接 🎞️](#node-26) | `HAIGC_VideoConcat` | 5 / 9 | `IMAGE` · `AUDIO` · `HAIGC_VIDEOINFO` |
| [视频旋转 🔄](#node-27) | `HAIGC_VideoRotate` | 3 / 0 | `IMAGE` · `INT` · `FLOAT` |
| [视频混剪 🎞️](#node-28) | `HAIGC_VideoMontage` | 5 / 2 | `IMAGE` · `INT` · `FLOAT` |
| [视频缩放 📐](#node-29) | `HAIGC_VideoResize` | 5 / 0 | `IMAGE` · `INT` · `FLOAT` |
| [视频翻转 🔀](#node-30) | `HAIGC_VideoFlip` | 3 / 0 | `IMAGE` · `INT` · `FLOAT` |

<a name="node-21"></a>

### 视频剪辑预览 🎬

工作流标识 `HAIGC_VideoPreview`　·　菜单 `HAIGC工具集/视频剪辑`

```mermaid
flowchart LR
    N["视频剪辑预览"]
    A["起始帧 · INT<br/>结束帧 · INT<br/>剪辑模式 · COMBO<br/>seed · INT"] -->|必填| N
    B["视频 · IMAGE<br/>音频 · AUDIO<br/>视频信息 · HAIGC_VIDEOINFO"] -->|可选| N
    N -->|输出| Z["视频 · IMAGE<br/>音频 · AUDIO<br/>视频信息 · HAIGC_VIDEOINFO<br/>起始帧 · INT<br/>另有 1 项"]
    style N fill:#ede9fe,stroke:#8b5cf6,color:#4c1d95
    style A fill:#e0f2fe,stroke:#0284c7,color:#0c4a6e
    style B fill:#fef3c7,stroke:#d97706,color:#78350f
    style Z fill:#ccfbf1,stroke:#0d9488,color:#134e4a
```

| 方向 | 端口或参数 | 数据类型 | 说明或取值 |
|:---|:---|:---|:---|
| 必填 | `起始帧` | `INT` | 0 ～ 100000 |
| 必填 | `结束帧` | `INT` | 0 ～ 100000 |
| 必填 | `剪辑模式` | `COMBO` | 下拉选项 |
| 必填 | `seed` | `INT` | 整数 |
| 可选 | `视频` | `IMAGE` | 图像批次 |
| 可选 | `音频` | `AUDIO` | 音频 |
| 可选 | `视频信息` | `HAIGC_VIDEOINFO` | — |
| 输出 1 | `视频` | `IMAGE` | 图像批次 |
| 输出 2 | `音频` | `AUDIO` | 音频 |
| 输出 3 | `视频信息` | `HAIGC_VIDEOINFO` | — |
| 输出 4 | `起始帧` | `INT` | 整数 |
| 输出 5 | `结束帧` | `INT` | 整数 |

可作为工作流执行终点。

<a name="node-22"></a>

### 视频加载器 📂

工作流标识 `HAIGC_VideoLoader`　·　菜单 `HAIGC工具集/视频剪辑`

```mermaid
flowchart LR
    N["视频加载器"]
    A["视频文件 · COMBO<br/>起始帧 · INT<br/>结束帧 · INT<br/>帧率 · FLOAT<br/>另有 1 项"] -->|必填| N
    B["视频路径 · STRING<br/>目标宽度 · INT<br/>目标高度 · INT"] -->|可选| N
    N -->|输出| Z["视频 · IMAGE<br/>音频 · AUDIO<br/>video_info · HAIGC_VIDEOINFO"]
    style N fill:#ede9fe,stroke:#8b5cf6,color:#4c1d95
    style A fill:#e0f2fe,stroke:#0284c7,color:#0c4a6e
    style B fill:#fef3c7,stroke:#d97706,color:#78350f
    style Z fill:#ccfbf1,stroke:#0d9488,color:#134e4a
```

| 方向 | 端口或参数 | 数据类型 | 说明或取值 |
|:---|:---|:---|:---|
| 必填 | `视频文件` | `COMBO` | 下拉选项 |
| 必填 | `起始帧` | `INT` | 0 ～ 100000 |
| 必填 | `结束帧` | `INT` | 0 ～ 100000 |
| 必填 | `帧率` | `FLOAT` | 0.0 ～ 120.0 |
| 必填 | `跳帧` | `INT` | 1 ～ 10 |
| 可选 | `视频路径` | `STRING` | 文本 |
| 可选 | `目标宽度` | `INT` | 0 ～ 4096 |
| 可选 | `目标高度` | `INT` | 0 ～ 4096 |
| 输出 1 | `视频` | `IMAGE` | 图像批次 |
| 输出 2 | `音频` | `AUDIO` | 音频 |
| 输出 3 | `video_info` | `HAIGC_VIDEOINFO` | — |

<a name="node-23"></a>

### 视频变速 🎬

工作流标识 `HAIGC_VideoSpeed`　·　菜单 `HAIGC工具集/视频剪辑`

```mermaid
flowchart LR
    N["视频变速"]
    A["images · IMAGE<br/>视频帧率 · FLOAT<br/>变速模式 · COMBO<br/>速度倍数 · FLOAT<br/>另有 2 项"] -->|必填| N
    N -->|输出| Z["视频 · IMAGE<br/>输出帧数 · INT<br/>输出时长 · FLOAT"]
    style N fill:#ede9fe,stroke:#8b5cf6,color:#4c1d95
    style A fill:#e0f2fe,stroke:#0284c7,color:#0c4a6e
    style Z fill:#ccfbf1,stroke:#0d9488,color:#134e4a
```

| 方向 | 端口或参数 | 数据类型 | 说明或取值 |
|:---|:---|:---|:---|
| 必填 | `images` | `IMAGE` | 图像批次 |
| 必填 | `视频帧率` | `FLOAT` | 1.0 ～ 120.0 |
| 必填 | `变速模式` | `COMBO` | 下拉选项 |
| 必填 | `速度倍数` | `FLOAT` | 0.1 ～ 10.0 |
| 必填 | `定格帧位置` | `INT` | 0 ～ 100000 |
| 必填 | `定格时长` | `FLOAT` | 0.1 ～ 60.0 |
| 输出 1 | `视频` | `IMAGE` | 图像批次 |
| 输出 2 | `输出帧数` | `INT` | 整数 |
| 输出 3 | `输出时长` | `FLOAT` | 浮点数 |

<a name="node-24"></a>

### 视频循环 🔁

工作流标识 `HAIGC_VideoLoop`　·　菜单 `HAIGC工具集/视频剪辑`

```mermaid
flowchart LR
    N["视频循环"]
    A["images · IMAGE<br/>视频帧率 · FLOAT<br/>循环次数 · INT"] -->|必填| N
    N -->|输出| Z["视频 · IMAGE<br/>输出帧数 · INT<br/>输出时长 · FLOAT"]
    style N fill:#ede9fe,stroke:#8b5cf6,color:#4c1d95
    style A fill:#e0f2fe,stroke:#0284c7,color:#0c4a6e
    style Z fill:#ccfbf1,stroke:#0d9488,color:#134e4a
```

| 方向 | 端口或参数 | 数据类型 | 说明或取值 |
|:---|:---|:---|:---|
| 必填 | `images` | `IMAGE` | 图像批次 |
| 必填 | `视频帧率` | `FLOAT` | 1.0 ～ 120.0 |
| 必填 | `循环次数` | `INT` | 2 ～ 100 |
| 输出 1 | `视频` | `IMAGE` | 图像批次 |
| 输出 2 | `输出帧数` | `INT` | 整数 |
| 输出 3 | `输出时长` | `FLOAT` | 浮点数 |

<a name="node-25"></a>

### 视频截取 ✂️

工作流标识 `HAIGC_VideoTrim`　·　菜单 `HAIGC工具集/视频剪辑`

```mermaid
flowchart LR
    N["视频截取"]
    A["images · IMAGE<br/>视频帧率 · FLOAT<br/>裁剪模式 · COMBO<br/>开始时间 · FLOAT<br/>另有 3 项"] -->|必填| N
    B["audio · AUDIO"] -->|可选| N
    N -->|输出| Z["视频 · IMAGE<br/>音频 · AUDIO<br/>输出帧数 · INT<br/>输出时长 · FLOAT"]
    style N fill:#ede9fe,stroke:#8b5cf6,color:#4c1d95
    style A fill:#e0f2fe,stroke:#0284c7,color:#0c4a6e
    style B fill:#fef3c7,stroke:#d97706,color:#78350f
    style Z fill:#ccfbf1,stroke:#0d9488,color:#134e4a
```

| 方向 | 端口或参数 | 数据类型 | 说明或取值 |
|:---|:---|:---|:---|
| 必填 | `images` | `IMAGE` | 图像批次 |
| 必填 | `视频帧率` | `FLOAT` | 1.0 ～ 120.0 |
| 必填 | `裁剪模式` | `COMBO` | 下拉选项 |
| 必填 | `开始时间` | `FLOAT` | 0.0 ～ 3600.0 |
| 必填 | `结束时间` | `FLOAT` | 0.0 ～ 3600.0 |
| 必填 | `开始帧` | `INT` | 0 ～ 100000 |
| 必填 | `结束帧` | `INT` | 0 ～ 100000 |
| 可选 | `audio` | `AUDIO` | 音频 |
| 输出 1 | `视频` | `IMAGE` | 图像批次 |
| 输出 2 | `音频` | `AUDIO` | 音频 |
| 输出 3 | `输出帧数` | `INT` | 整数 |
| 输出 4 | `输出时长` | `FLOAT` | 浮点数 |

<a name="node-26"></a>

### 视频拼接 🎞️

工作流标识 `HAIGC_VideoConcat`　·　菜单 `HAIGC工具集/视频剪辑`

```mermaid
flowchart LR
    N["视频拼接"]
    A["视频_1 · HAIGC_VIDEOINFO<br/>目标宽度 · INT<br/>目标高度 · INT<br/>目标帧率 · FLOAT<br/>另有 1 项"] -->|必填| N
    B["视频_2 · HAIGC_VIDEOINFO<br/>视频_3 · HAIGC_VIDEOINFO<br/>视频_4 · HAIGC_VIDEOINFO<br/>视频_5 · HAIGC_VIDEOINFO<br/>另有 5 项"] -->|可选| N
    N -->|输出| Z["拼接图像 · IMAGE<br/>拼接音频 · AUDIO<br/>视频信息 · HAIGC_VIDEOINFO"]
    style N fill:#ede9fe,stroke:#8b5cf6,color:#4c1d95
    style A fill:#e0f2fe,stroke:#0284c7,color:#0c4a6e
    style B fill:#fef3c7,stroke:#d97706,color:#78350f
    style Z fill:#ccfbf1,stroke:#0d9488,color:#134e4a
```

| 方向 | 端口或参数 | 数据类型 | 说明或取值 |
|:---|:---|:---|:---|
| 必填 | `视频_1` | `HAIGC_VIDEOINFO` | — |
| 必填 | `目标宽度` | `INT` | 0 ～ 4096 |
| 必填 | `目标高度` | `INT` | 0 ～ 4096 |
| 必填 | `目标帧率` | `FLOAT` | 0.0 ～ 120.0 |
| 必填 | `缩放模式` | `COMBO` | 下拉选项 |
| 可选 | `视频_2` | `HAIGC_VIDEOINFO` | — |
| 可选 | `视频_3` | `HAIGC_VIDEOINFO` | — |
| 可选 | `视频_4` | `HAIGC_VIDEOINFO` | — |
| 可选 | `视频_5` | `HAIGC_VIDEOINFO` | — |
| 可选 | `视频_6` | `HAIGC_VIDEOINFO` | — |
| 可选 | `视频_7` | `HAIGC_VIDEOINFO` | — |
| 可选 | `视频_8` | `HAIGC_VIDEOINFO` | — |
| 可选 | `视频_9` | `HAIGC_VIDEOINFO` | — |
| 可选 | `视频_10` | `HAIGC_VIDEOINFO` | — |
| 输出 1 | `拼接图像` | `IMAGE` | 图像批次 |
| 输出 2 | `拼接音频` | `AUDIO` | 音频 |
| 输出 3 | `视频信息` | `HAIGC_VIDEOINFO` | — |

<a name="node-27"></a>

### 视频旋转 🔄

工作流标识 `HAIGC_VideoRotate`　·　菜单 `HAIGC工具集/视频剪辑`

```mermaid
flowchart LR
    N["视频旋转"]
    A["images · IMAGE<br/>视频帧率 · FLOAT<br/>旋转角度 · COMBO"] -->|必填| N
    N -->|输出| Z["视频 · IMAGE<br/>输出帧数 · INT<br/>输出时长 · FLOAT"]
    style N fill:#ede9fe,stroke:#8b5cf6,color:#4c1d95
    style A fill:#e0f2fe,stroke:#0284c7,color:#0c4a6e
    style Z fill:#ccfbf1,stroke:#0d9488,color:#134e4a
```

| 方向 | 端口或参数 | 数据类型 | 说明或取值 |
|:---|:---|:---|:---|
| 必填 | `images` | `IMAGE` | 图像批次 |
| 必填 | `视频帧率` | `FLOAT` | 1.0 ～ 120.0 |
| 必填 | `旋转角度` | `COMBO` | 下拉选项 |
| 输出 1 | `视频` | `IMAGE` | 图像批次 |
| 输出 2 | `输出帧数` | `INT` | 整数 |
| 输出 3 | `输出时长` | `FLOAT` | 浮点数 |

<a name="node-28"></a>

### 视频混剪 🎞️

工作流标识 `HAIGC_VideoMontage`　·　菜单 `HAIGC工具集/视频剪辑`

```mermaid
flowchart LR
    N["视频混剪"]
    A["video1 · IMAGE<br/>video2 · IMAGE<br/>视频帧率 · FLOAT<br/>混剪模式 · COMBO<br/>另有 1 项"] -->|必填| N
    B["video3 · IMAGE<br/>video4 · IMAGE"] -->|可选| N
    N -->|输出| Z["视频 · IMAGE<br/>输出帧数 · INT<br/>输出时长 · FLOAT"]
    style N fill:#ede9fe,stroke:#8b5cf6,color:#4c1d95
    style A fill:#e0f2fe,stroke:#0284c7,color:#0c4a6e
    style B fill:#fef3c7,stroke:#d97706,color:#78350f
    style Z fill:#ccfbf1,stroke:#0d9488,color:#134e4a
```

| 方向 | 端口或参数 | 数据类型 | 说明或取值 |
|:---|:---|:---|:---|
| 必填 | `video1` | `IMAGE` | 图像批次 |
| 必填 | `video2` | `IMAGE` | 图像批次 |
| 必填 | `视频帧率` | `FLOAT` | 1.0 ～ 120.0 |
| 必填 | `混剪模式` | `COMBO` | 下拉选项 |
| 必填 | `每段时长` | `FLOAT` | 0.1 ～ 10.0 |
| 可选 | `video3` | `IMAGE` | 图像批次 |
| 可选 | `video4` | `IMAGE` | 图像批次 |
| 输出 1 | `视频` | `IMAGE` | 图像批次 |
| 输出 2 | `输出帧数` | `INT` | 整数 |
| 输出 3 | `输出时长` | `FLOAT` | 浮点数 |

<a name="node-29"></a>

### 视频缩放 📐

工作流标识 `HAIGC_VideoResize`　·　菜单 `HAIGC工具集/视频剪辑`

```mermaid
flowchart LR
    N["视频缩放"]
    A["images · IMAGE<br/>视频帧率 · FLOAT<br/>目标宽度 · INT<br/>目标高度 · INT<br/>另有 1 项"] -->|必填| N
    N -->|输出| Z["视频 · IMAGE<br/>输出帧数 · INT<br/>输出时长 · FLOAT"]
    style N fill:#ede9fe,stroke:#8b5cf6,color:#4c1d95
    style A fill:#e0f2fe,stroke:#0284c7,color:#0c4a6e
    style Z fill:#ccfbf1,stroke:#0d9488,color:#134e4a
```

| 方向 | 端口或参数 | 数据类型 | 说明或取值 |
|:---|:---|:---|:---|
| 必填 | `images` | `IMAGE` | 图像批次 |
| 必填 | `视频帧率` | `FLOAT` | 1.0 ～ 120.0 |
| 必填 | `目标宽度` | `INT` | 1 ～ 10000 |
| 必填 | `目标高度` | `INT` | 1 ～ 10000 |
| 必填 | `缩放算法` | `COMBO` | 下拉选项 |
| 输出 1 | `视频` | `IMAGE` | 图像批次 |
| 输出 2 | `输出帧数` | `INT` | 整数 |
| 输出 3 | `输出时长` | `FLOAT` | 浮点数 |

<a name="node-30"></a>

### 视频翻转 🔀

工作流标识 `HAIGC_VideoFlip`　·　菜单 `HAIGC工具集/视频剪辑`

```mermaid
flowchart LR
    N["视频翻转"]
    A["images · IMAGE<br/>视频帧率 · FLOAT<br/>翻转方式 · COMBO"] -->|必填| N
    N -->|输出| Z["视频 · IMAGE<br/>输出帧数 · INT<br/>输出时长 · FLOAT"]
    style N fill:#ede9fe,stroke:#8b5cf6,color:#4c1d95
    style A fill:#e0f2fe,stroke:#0284c7,color:#0c4a6e
    style Z fill:#ccfbf1,stroke:#0d9488,color:#134e4a
```

| 方向 | 端口或参数 | 数据类型 | 说明或取值 |
|:---|:---|:---|:---|
| 必填 | `images` | `IMAGE` | 图像批次 |
| 必填 | `视频帧率` | `FLOAT` | 1.0 ～ 120.0 |
| 必填 | `翻转方式` | `COMBO` | 下拉选项 |
| 输出 1 | `视频` | `IMAGE` | 图像批次 |
| 输出 2 | `输出帧数` | `INT` | 整数 |
| 输出 3 | `输出时长` | `FLOAT` | 浮点数 |

[返回节点索引](../README.md#catalog)　·　[上一页](ports-02.md)　·　[下一页](ports-04.md)
