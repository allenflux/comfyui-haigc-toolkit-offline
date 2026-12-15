# HAIGC Toolkit · Node reference

[Node index](nodes.md) · [Previous](ports-02.md) · [Next](ports-04.md)

| Node | Workflow ID (class_type) | Required / optional | Outputs |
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

Workflow ID `HAIGC_VideoPreview` · Menu `HAIGC工具集/视频剪辑`

![视频剪辑预览 🎬 · wiring diagram](../docs-cn/art/node-021.svg)

| Direction | Port or parameter | Type | Values or description |
|:---|:---|:---|:---|
| Required | `起始帧` | `INT` | 0 to 100000 |
| Required | `结束帧` | `INT` | 0 to 100000 |
| Required | `剪辑模式` | `COMBO` | Dropdown |
| Required | `seed` | `INT` | Integer |
| Optional | `视频` | `IMAGE` | Image batch |
| Optional | `音频` | `AUDIO` | Audio |
| Optional | `视频信息` | `HAIGC_VIDEOINFO` | — |
| Output 1 | `视频` | `IMAGE` | Image batch |
| Output 2 | `音频` | `AUDIO` | Audio |
| Output 3 | `视频信息` | `HAIGC_VIDEOINFO` | — |
| Output 4 | `起始帧` | `INT` | Integer |
| Output 5 | `结束帧` | `INT` | Integer |

This node can serve as a workflow output.

<a name="node-22"></a>

### 视频加载器 📂

Workflow ID `HAIGC_VideoLoader` · Menu `HAIGC工具集/视频剪辑`

![视频加载器 📂 · wiring diagram](../docs-cn/art/node-022.svg)

| Direction | Port or parameter | Type | Values or description |
|:---|:---|:---|:---|
| Required | `视频文件` | `COMBO` | Dropdown |
| Required | `起始帧` | `INT` | 0 to 100000 |
| Required | `结束帧` | `INT` | 0 to 100000 |
| Required | `帧率` | `FLOAT` | 0.0 to 120.0 |
| Required | `跳帧` | `INT` | 1 to 10 |
| Optional | `视频路径` | `STRING` | Text |
| Optional | `目标宽度` | `INT` | 0 to 4096 |
| Optional | `目标高度` | `INT` | 0 to 4096 |
| Output 1 | `视频` | `IMAGE` | Image batch |
| Output 2 | `音频` | `AUDIO` | Audio |
| Output 3 | `video_info` | `HAIGC_VIDEOINFO` | — |

<a name="node-23"></a>

### 视频变速 🎬

Workflow ID `HAIGC_VideoSpeed` · Menu `HAIGC工具集/视频剪辑`

![视频变速 🎬 · wiring diagram](../docs-cn/art/node-023.svg)

| Direction | Port or parameter | Type | Values or description |
|:---|:---|:---|:---|
| Required | `images` | `IMAGE` | Image batch |
| Required | `视频帧率` | `FLOAT` | 1.0 to 120.0 |
| Required | `变速模式` | `COMBO` | Dropdown |
| Required | `速度倍数` | `FLOAT` | 0.1 to 10.0 |
| Required | `定格帧位置` | `INT` | 0 to 100000 |
| Required | `定格时长` | `FLOAT` | 0.1 to 60.0 |
| Output 1 | `视频` | `IMAGE` | Image batch |
| Output 2 | `输出帧数` | `INT` | Integer |
| Output 3 | `输出时长` | `FLOAT` | Float |

<a name="node-24"></a>

### 视频循环 🔁

Workflow ID `HAIGC_VideoLoop` · Menu `HAIGC工具集/视频剪辑`

![视频循环 🔁 · wiring diagram](../docs-cn/art/node-024.svg)

| Direction | Port or parameter | Type | Values or description |
|:---|:---|:---|:---|
| Required | `images` | `IMAGE` | Image batch |
| Required | `视频帧率` | `FLOAT` | 1.0 to 120.0 |
| Required | `循环次数` | `INT` | 2 to 100 |
| Output 1 | `视频` | `IMAGE` | Image batch |
| Output 2 | `输出帧数` | `INT` | Integer |
| Output 3 | `输出时长` | `FLOAT` | Float |

<a name="node-25"></a>

### 视频截取 ✂️

Workflow ID `HAIGC_VideoTrim` · Menu `HAIGC工具集/视频剪辑`

![视频截取 ✂️ · wiring diagram](../docs-cn/art/node-025.svg)

| Direction | Port or parameter | Type | Values or description |
|:---|:---|:---|:---|
| Required | `images` | `IMAGE` | Image batch |
| Required | `视频帧率` | `FLOAT` | 1.0 to 120.0 |
| Required | `裁剪模式` | `COMBO` | Dropdown |
| Required | `开始时间` | `FLOAT` | 0.0 to 3600.0 |
| Required | `结束时间` | `FLOAT` | 0.0 to 3600.0 |
| Required | `开始帧` | `INT` | 0 to 100000 |
| Required | `结束帧` | `INT` | 0 to 100000 |
| Optional | `audio` | `AUDIO` | Audio |
| Output 1 | `视频` | `IMAGE` | Image batch |
| Output 2 | `音频` | `AUDIO` | Audio |
| Output 3 | `输出帧数` | `INT` | Integer |
| Output 4 | `输出时长` | `FLOAT` | Float |

<a name="node-26"></a>

### 视频拼接 🎞️

Workflow ID `HAIGC_VideoConcat` · Menu `HAIGC工具集/视频剪辑`

![视频拼接 🎞️ · wiring diagram](../docs-cn/art/node-026.svg)

| Direction | Port or parameter | Type | Values or description |
|:---|:---|:---|:---|
| Required | `视频_1` | `HAIGC_VIDEOINFO` | — |
| Required | `目标宽度` | `INT` | 0 to 4096 |
| Required | `目标高度` | `INT` | 0 to 4096 |
| Required | `目标帧率` | `FLOAT` | 0.0 to 120.0 |
| Required | `缩放模式` | `COMBO` | Dropdown |
| Optional | `视频_2` | `HAIGC_VIDEOINFO` | — |
| Optional | `视频_3` | `HAIGC_VIDEOINFO` | — |
| Optional | `视频_4` | `HAIGC_VIDEOINFO` | — |
| Optional | `视频_5` | `HAIGC_VIDEOINFO` | — |
| Optional | `视频_6` | `HAIGC_VIDEOINFO` | — |
| Optional | `视频_7` | `HAIGC_VIDEOINFO` | — |
| Optional | `视频_8` | `HAIGC_VIDEOINFO` | — |
| Optional | `视频_9` | `HAIGC_VIDEOINFO` | — |
| Optional | `视频_10` | `HAIGC_VIDEOINFO` | — |
| Output 1 | `拼接图像` | `IMAGE` | Image batch |
| Output 2 | `拼接音频` | `AUDIO` | Audio |
| Output 3 | `视频信息` | `HAIGC_VIDEOINFO` | — |

<a name="node-27"></a>

### 视频旋转 🔄

Workflow ID `HAIGC_VideoRotate` · Menu `HAIGC工具集/视频剪辑`

![视频旋转 🔄 · wiring diagram](../docs-cn/art/node-027.svg)

| Direction | Port or parameter | Type | Values or description |
|:---|:---|:---|:---|
| Required | `images` | `IMAGE` | Image batch |
| Required | `视频帧率` | `FLOAT` | 1.0 to 120.0 |
| Required | `旋转角度` | `COMBO` | Dropdown |
| Output 1 | `视频` | `IMAGE` | Image batch |
| Output 2 | `输出帧数` | `INT` | Integer |
| Output 3 | `输出时长` | `FLOAT` | Float |

<a name="node-28"></a>

### 视频混剪 🎞️

Workflow ID `HAIGC_VideoMontage` · Menu `HAIGC工具集/视频剪辑`

![视频混剪 🎞️ · wiring diagram](../docs-cn/art/node-028.svg)

| Direction | Port or parameter | Type | Values or description |
|:---|:---|:---|:---|
| Required | `video1` | `IMAGE` | Image batch |
| Required | `video2` | `IMAGE` | Image batch |
| Required | `视频帧率` | `FLOAT` | 1.0 to 120.0 |
| Required | `混剪模式` | `COMBO` | Dropdown |
| Required | `每段时长` | `FLOAT` | 0.1 to 10.0 |
| Optional | `video3` | `IMAGE` | Image batch |
| Optional | `video4` | `IMAGE` | Image batch |
| Output 1 | `视频` | `IMAGE` | Image batch |
| Output 2 | `输出帧数` | `INT` | Integer |
| Output 3 | `输出时长` | `FLOAT` | Float |

<a name="node-29"></a>

### 视频缩放 📐

Workflow ID `HAIGC_VideoResize` · Menu `HAIGC工具集/视频剪辑`

![视频缩放 📐 · wiring diagram](../docs-cn/art/node-029.svg)

| Direction | Port or parameter | Type | Values or description |
|:---|:---|:---|:---|
| Required | `images` | `IMAGE` | Image batch |
| Required | `视频帧率` | `FLOAT` | 1.0 to 120.0 |
| Required | `目标宽度` | `INT` | 1 to 10000 |
| Required | `目标高度` | `INT` | 1 to 10000 |
| Required | `缩放算法` | `COMBO` | Dropdown |
| Output 1 | `视频` | `IMAGE` | Image batch |
| Output 2 | `输出帧数` | `INT` | Integer |
| Output 3 | `输出时长` | `FLOAT` | Float |

<a name="node-30"></a>

### 视频翻转 🔀

Workflow ID `HAIGC_VideoFlip` · Menu `HAIGC工具集/视频剪辑`

![视频翻转 🔀 · wiring diagram](../docs-cn/art/node-030.svg)

| Direction | Port or parameter | Type | Values or description |
|:---|:---|:---|:---|
| Required | `images` | `IMAGE` | Image batch |
| Required | `视频帧率` | `FLOAT` | 1.0 to 120.0 |
| Required | `翻转方式` | `COMBO` | Dropdown |
| Output 1 | `视频` | `IMAGE` | Image batch |
| Output 2 | `输出帧数` | `INT` | Integer |
| Output 3 | `输出时长` | `FLOAT` | Float |

[Node index](nodes.md) · [Previous](ports-02.md) · [Next](ports-04.md)
