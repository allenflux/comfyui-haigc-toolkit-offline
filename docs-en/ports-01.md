# HAIGC Toolkit · Node reference

[Node index](nodes.md) · [Next](ports-02.md)

| Node | Workflow ID (class_type) | Required / optional | Outputs |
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

Workflow ID `HAIGC_ImageBatchDuplicate` · Menu `HAIGC工具集/图片处理`

![图像批次复制 🔄 · wiring diagram](../docs-cn/art/node-001.svg)

| Direction | Port or parameter | Type | Values or description |
|:---|:---|:---|:---|
| Required | `images` | `IMAGE` | Image batch |
| Required | `复制次数` | `INT` | 0 to 100 |
| Required | `复制模式` | `COMBO` | Dropdown |
| Optional | `audio` | `AUDIO` | Audio |
| Output 1 | `图像批次` | `IMAGE` | Image batch |
| Output 2 | `音频` | `AUDIO` | Audio |
| Output 3 | `原始数量` | `INT` | Integer |
| Output 4 | `输出数量` | `INT` | Integer |

<a name="node-2"></a>

### 图片批次累积 📦

Workflow ID `HAIGC_ImageAccumulator` · Menu `HAIGC工具集/图片处理`

![图片批次累积 📦 · wiring diagram](../docs-cn/art/node-002.svg)

| Direction | Port or parameter | Type | Values or description |
|:---|:---|:---|:---|
| Required | `批次重复次数` | `INT` | 1 to 100 |
| Required | `最大累积数量` | `INT` | 1 to 10000 |
| Required | `触发输出` | `BOOLEAN` | Boolean |
| Required | `清空缓存` | `BOOLEAN` | Boolean |
| Optional | `images` | `IMAGE` | Image batch |
| Output 1 | `图像批次` | `IMAGE` | Image batch |
| Output 2 | `累积数量` | `INT` | Integer |
| Output 3 | `总帧数` | `INT` | Integer |

<a name="node-3"></a>

### 关键帧动画 🎬

Workflow ID `HAIGC_VideoKeyframe` · Menu `HAIGC工具集/视频剪辑`

![关键帧动画 🎬 · wiring diagram](../docs-cn/art/node-003.svg)

| Direction | Port or parameter | Type | Values or description |
|:---|:---|:---|:---|
| Required | `images` | `IMAGE` | Image batch |
| Required | `视频帧率` | `FLOAT` | 1.0 to 120.0 |
| Required | `动画类型` | `COMBO` | Dropdown |
| Required | `起始X` | `FLOAT` | -1.0 to 1.0 |
| Required | `结束X` | `FLOAT` | -1.0 to 1.0 |
| Required | `起始Y` | `FLOAT` | -1.0 to 1.0 |
| Required | `结束Y` | `FLOAT` | -1.0 to 1.0 |
| Required | `起始缩放` | `FLOAT` | 0.1 to 3.0 |
| Required | `结束缩放` | `FLOAT` | 0.1 to 3.0 |
| Required | `起始透明度` | `FLOAT` | 0.0 to 1.0 |
| Required | `结束透明度` | `FLOAT` | 0.0 to 1.0 |
| Required | `缓动方式` | `COMBO` | Dropdown |
| Output 1 | `视频` | `IMAGE` | Image batch |
| Output 2 | `输出帧数` | `INT` | Integer |
| Output 3 | `输出时长` | `FLOAT` | Float |

<a name="node-4"></a>

### 分镜识别 🎯

Workflow ID `HAIGC_VideoSceneDetect` · Menu `HAIGC工具集/视频剪辑`

![分镜识别 🎯 · wiring diagram](../docs-cn/art/node-004.svg)

| Direction | Port or parameter | Type | Values or description |
|:---|:---|:---|:---|
| Required | `images` | `IMAGE` | Image batch |
| Required | `视频帧率` | `FLOAT` | 1.0 to 120.0 |
| Required | `检测灵敏度` | `COMBO` | Dropdown |
| Required | `最小场景时长` | `FLOAT` | 0.1 to 10.0 |
| Required | `输出模式` | `COMBO` | Dropdown |
| Optional | `场景索引` | `INT` | 1 to 100 |
| Output 1 | `视频` | `IMAGE` | Image batch |
| Output 2 | `场景信息` | `STRING` | Text |
| Output 3 | `场景数量` | `INT` | Integer |
| Output 4 | `场景数据` | `STRING` | Text |

<a name="node-5"></a>

### 分镜转接 🎬

Workflow ID `HAIGC_VideoSceneSplitter` · Menu `HAIGC工具集/视频剪辑`

![分镜转接 🎬 · wiring diagram](../docs-cn/art/node-005.svg)

| Direction | Port or parameter | Type | Values or description |
|:---|:---|:---|:---|
| Required | `images` | `IMAGE` | Image batch |
| Required | `场景数据` | `STRING` | Text |
| Required | `输出1场景序号` | `INT` | 1 to 100 |
| Required | `输出2场景序号` | `INT` | 0 to 100 |
| Required | `输出3场景序号` | `INT` | 0 to 100 |
| Required | `输出4场景序号` | `INT` | 0 to 100 |
| Required | `输出5场景序号` | `INT` | 0 to 100 |
| Output 1 | `场景1` | `IMAGE` | Image batch |
| Output 2 | `场景2` | `IMAGE` | Image batch |
| Output 3 | `场景3` | `IMAGE` | Image batch |
| Output 4 | `场景4` | `IMAGE` | Image batch |
| Output 5 | `场景5` | `IMAGE` | Image batch |

<a name="node-6"></a>

### 分镜音视频裁剪 🎧

Workflow ID `HAIGC_VideoSceneAVSplit` · Menu `HAIGC工具集/视频剪辑`

![分镜音视频裁剪 🎧 · wiring diagram](../docs-cn/art/node-006.svg)

| Direction | Port or parameter | Type | Values or description |
|:---|:---|:---|:---|
| Required | `images` | `IMAGE` | Image batch |
| Required | `audio` | `AUDIO` | Audio |
| Required | `场景数据` | `STRING` | Text |
| Required | `场景序号` | `INT` | 1 to 100 |
| Output 1 | `视频` | `IMAGE` | Image batch |
| Output 2 | `音频` | `AUDIO` | Audio |
| Output 3 | `场景信息` | `STRING` | Text |

<a name="node-7"></a>

### 加载音频(结束时间) 🎵

Workflow ID `HAIGC_LoadAudioEnd` · Menu `HAIGC工具集/视频剪辑`

![加载音频(结束时间) 🎵 · wiring diagram](../docs-cn/art/node-007.svg)

| Direction | Port or parameter | Type | Values or description |
|:---|:---|:---|:---|
| Required | `audio_file` | `COMBO` | Dropdown |
| Required | `结束时间` | `FLOAT` | 0 to 100000 |
| Output 1 | `音频` | `AUDIO` | Audio |
| Output 2 | `结束时间` | `FLOAT` | Float |

<a name="node-8"></a>

### 加载音频(起始时间) 🎵

Workflow ID `HAIGC_LoadAudioStart` · Menu `HAIGC工具集/视频剪辑`

![加载音频(起始时间) 🎵 · wiring diagram](../docs-cn/art/node-008.svg)

| Direction | Port or parameter | Type | Values or description |
|:---|:---|:---|:---|
| Required | `audio_file` | `COMBO` | Dropdown |
| Required | `起始时间` | `FLOAT` | 0 to 100000 |
| Output 1 | `音频` | `AUDIO` | Audio |
| Output 2 | `起始时间` | `FLOAT` | Float |

<a name="node-9"></a>

### 卡点效果 💥

Workflow ID `HAIGC_VideoBeat` · Menu `HAIGC工具集/视频剪辑`

![卡点效果 💥 · wiring diagram](../docs-cn/art/node-009.svg)

| Direction | Port or parameter | Type | Values or description |
|:---|:---|:---|:---|
| Required | `images` | `IMAGE` | Image batch |
| Required | `视频帧率` | `FLOAT` | 1.0 to 120.0 |
| Required | `卡点效果` | `COMBO` | Dropdown |
| Required | `卡点间隔` | `FLOAT` | 0.1 to 5.0 |
| Required | `效果强度` | `FLOAT` | 0.1 to 3.0 |
| Required | `效果时长` | `FLOAT` | 0.03 to 3.0 |
| Output 1 | `视频` | `IMAGE` | Image batch |
| Output 2 | `输出帧数` | `INT` | Integer |
| Output 3 | `输出时长` | `FLOAT` | Float |

<a name="node-10"></a>

### 图片插入视频 🖼️

Workflow ID `HAIGC_VideoImageInsert` · Menu `HAIGC工具集/视频剪辑`

![图片插入视频 🖼️ · wiring diagram](../docs-cn/art/node-010.svg)

| Direction | Port or parameter | Type | Values or description |
|:---|:---|:---|:---|
| Required | `视频` | `IMAGE` | Image batch |
| Required | `插入图片` | `IMAGE` | Image batch |
| Required | `视频帧率` | `FLOAT` | 1.0 to 120.0 |
| Required | `插入时间` | `FLOAT` | 0.0 to 3600.0 |
| Required | `插入时长` | `FLOAT` | 0.01 to 3600.0 |
| Output 1 | `视频` | `IMAGE` | Image batch |
| Output 2 | `输出帧数` | `INT` | Integer |
| Output 3 | `输出时长` | `FLOAT` | Float |

[Node index](nodes.md) · [Next](ports-02.md)
