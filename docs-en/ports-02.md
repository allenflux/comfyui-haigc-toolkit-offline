# HAIGC Toolkit · Node reference

[Node index](nodes.md) · [Previous](ports-01.md) · [Next](ports-03.md)

| Node | Workflow ID (class_type) | Required / optional | Outputs |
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

Workflow ID `HAIGC_VideoBatchWriter` · Menu `HAIGC工具集/视频剪辑`

![批量视频保存 💾 · wiring diagram](../docs-cn/art/node-011.svg)

| Direction | Port or parameter | Type | Values or description |
|:---|:---|:---|:---|
| Required | `视频1` | `IMAGE` | Image batch |
| Required | `视频帧率` | `FLOAT` | 1.0 to 120.0 |
| Required | `输出目录` | `STRING` | Text |
| Required | `文件名前缀` | `STRING` | Text |
| Required | `视频编码` | `COMBO` | Dropdown |
| Required | `视频质量` | `COMBO` | Dropdown |
| Required | `输出格式` | `COMBO` | Dropdown |
| Required | `自动添加时间戳` | `COMBO` | Dropdown |
| Optional | `视频2` | `IMAGE` | Image batch |
| Optional | `视频3` | `IMAGE` | Image batch |
| Optional | `视频4` | `IMAGE` | Image batch |
| Optional | `视频5` | `IMAGE` | Image batch |
| Output 1 | `保存路径` | `STRING` | Text |
| Output 2 | `文件列表` | `STRING` | Text |
| Output 3 | `成功数量` | `INT` | Integer |
| Output 4 | `报告` | `STRING` | Text |

This node can serve as a workflow output.

<a name="node-12"></a>

### 无限循环 ♾️

Workflow ID `HAIGC_VideoSeamlessLoop` · Menu `HAIGC工具集/视频剪辑`

![无限循环 ♾️ · wiring diagram](../docs-cn/art/node-012.svg)

| Direction | Port or parameter | Type | Values or description |
|:---|:---|:---|:---|
| Required | `images` | `IMAGE` | Image batch |
| Required | `视频帧率` | `FLOAT` | 1.0 to 120.0 |
| Required | `过渡时长` | `FLOAT` | 0.1 to 5.0 |
| Required | `过渡模式` | `COMBO` | Dropdown |
| Required | `循环次数` | `INT` | 1 to 20 |
| Output 1 | `视频` | `IMAGE` | Image batch |
| Output 2 | `输出帧数` | `INT` | Integer |
| Output 3 | `输出时长` | `FLOAT` | Float |

<a name="node-13"></a>

### 淡入淡出 🌅

Workflow ID `HAIGC_VideoFade` · Menu `HAIGC工具集/视频剪辑`

![淡入淡出 🌅 · wiring diagram](../docs-cn/art/node-013.svg)

| Direction | Port or parameter | Type | Values or description |
|:---|:---|:---|:---|
| Required | `images` | `IMAGE` | Image batch |
| Required | `视频帧率` | `FLOAT` | 1.0 to 120.0 |
| Required | `淡入时长` | `FLOAT` | 0.0 to 10.0 |
| Required | `淡出时长` | `FLOAT` | 0.0 to 10.0 |
| Output 1 | `视频` | `IMAGE` | Image batch |
| Output 2 | `输出帧数` | `INT` | Integer |
| Output 3 | `输出时长` | `FLOAT` | Float |

<a name="node-14"></a>

### 画中画 📺

Workflow ID `HAIGC_VideoPiP` · Menu `HAIGC工具集/视频剪辑`

![画中画 📺 · wiring diagram](../docs-cn/art/node-014.svg)

| Direction | Port or parameter | Type | Values or description |
|:---|:---|:---|:---|
| Required | `主视频` | `IMAGE` | Image batch |
| Required | `副视频` | `IMAGE` | Image batch |
| Required | `视频帧率` | `FLOAT` | 1.0 to 120.0 |
| Required | `副画面位置` | `COMBO` | Dropdown |
| Required | `副画面大小` | `FLOAT` | 0.1 to 0.8 |
| Required | `边距` | `INT` | 0 to 200 |
| Required | `副画面不透明度` | `FLOAT` | 0.0 to 1.0 |
| Required | `添加边框` | `COMBO` | Dropdown |
| Required | `边框颜色` | `COMBO` | Dropdown |
| Required | `边框宽度` | `INT` | 1 to 20 |
| Output 1 | `视频` | `IMAGE` | Image batch |
| Output 2 | `输出帧数` | `INT` | Integer |
| Output 3 | `输出时长` | `FLOAT` | Float |

<a name="node-15"></a>

### 画面裁切 ✂️

Workflow ID `HAIGC_VideoCrop` · Menu `HAIGC工具集/视频剪辑`

![画面裁切 ✂️ · wiring diagram](../docs-cn/art/node-015.svg)

| Direction | Port or parameter | Type | Values or description |
|:---|:---|:---|:---|
| Required | `images` | `IMAGE` | Image batch |
| Required | `视频帧率` | `FLOAT` | 1.0 to 120.0 |
| Required | `裁切X坐标` | `INT` | 0 to 10000 |
| Required | `裁切Y坐标` | `INT` | 0 to 10000 |
| Required | `裁切宽度` | `INT` | 1 to 10000 |
| Required | `裁切高度` | `INT` | 1 to 10000 |
| Output 1 | `视频` | `IMAGE` | Image batch |
| Output 2 | `输出帧数` | `INT` | Integer |
| Output 3 | `输出时长` | `FLOAT` | Float |

<a name="node-16"></a>

### 蒙版功能 🎭

Workflow ID `HAIGC_VideoMask` · Menu `HAIGC工具集/视频剪辑`

![蒙版功能 🎭 · wiring diagram](../docs-cn/art/node-016.svg)

| Direction | Port or parameter | Type | Values or description |
|:---|:---|:---|:---|
| Required | `video1` | `IMAGE` | Image batch |
| Required | `视频帧率` | `FLOAT` | 1.0 to 120.0 |
| Required | `多视频模式` | `COMBO` | Dropdown |
| Required | `蒙版类型` | `COMBO` | Dropdown |
| Required | `蒙版模式` | `COMBO` | Dropdown |
| Required | `起始中心X` | `FLOAT` | -0.5 to 1.5 |
| Required | `起始中心Y` | `FLOAT` | -0.5 to 1.5 |
| Required | `结束中心X` | `FLOAT` | -0.5 to 1.5 |
| Required | `结束中心Y` | `FLOAT` | -0.5 to 1.5 |
| Required | `起始宽度` | `FLOAT` | 0.0 to 2.0 |
| Required | `起始高度` | `FLOAT` | 0.0 to 2.0 |
| Required | `结束宽度` | `FLOAT` | 0.0 to 2.0 |
| Required | `结束高度` | `FLOAT` | 0.0 to 2.0 |
| Required | `起始旋转角度` | `FLOAT` | -360.0 to 360.0 |
| Required | `结束旋转角度` | `FLOAT` | -360.0 to 360.0 |
| Required | `羽化` | `INT` | 0 to 200 |
| Required | `不透明度` | `FLOAT` | 0.0 to 1.0 |
| Required | `启用动画` | `COMBO` | Dropdown |
| Required | `缓动方式` | `COMBO` | Dropdown |
| Required | `星形角数` | `INT` | 3 to 12 |
| Required | `条纹数量` | `INT` | 2 to 50 |
| Required | `填充颜色R` | `FLOAT` | 0.0 to 1.0 |
| Required | `填充颜色G` | `FLOAT` | 0.0 to 1.0 |
| Required | `填充颜色B` | `FLOAT` | 0.0 to 1.0 |
| Required | `叠加方式` | `COMBO` | Dropdown |
| Required | `video2权重` | `FLOAT` | 0.0 to 1.0 |
| Required | `video3权重` | `FLOAT` | 0.0 to 1.0 |
| Required | `拼接方向` | `COMBO` | Dropdown |
| Required | `拼接间隔` | `INT` | 0 to 50 |
| Optional | `video2` | `IMAGE` | Image batch |
| Optional | `video3` | `IMAGE` | Image batch |
| Output 1 | `视频` | `IMAGE` | Image batch |
| Output 2 | `输出帧数` | `INT` | Integer |
| Output 3 | `输出时长` | `FLOAT` | Float |

<a name="node-17"></a>

### 视频保存 💾

Workflow ID `HAIGC_VideoWriter` · Menu `HAIGC工具集/视频剪辑`

![视频保存 💾 · wiring diagram](../docs-cn/art/node-017.svg)

| Direction | Port or parameter | Type | Values or description |
|:---|:---|:---|:---|
| Required | `images` | `IMAGE` | Image batch |
| Required | `视频帧率` | `FLOAT` | 1.0 to 120.0 |
| Required | `输出路径` | `STRING` | Text |
| Required | `视频编码` | `COMBO` | Dropdown |
| Required | `视频质量` | `COMBO` | Dropdown |
| Required | `输出格式` | `COMBO` | Dropdown |
| Required | `自动添加时间戳` | `COMBO` | Dropdown |
| Optional | `音频` | `AUDIO` | Audio |
| Optional | `视频信息` | `HAIGC_VIDEOINFO` | — |
| Optional | `自定义比特率_Kbps` | `FLOAT` | 0.0 to 200000.0 |
| Optional | `音频比特率_Kbps` | `FLOAT` | 0.0 to 512.0 |
| Output 1 | `视频` | `IMAGE` | Image batch |
| Output 2 | `音频` | `AUDIO` | Audio |
| Output 3 | `视频信息` | `HAIGC_VIDEOINFO` | — |
| Output 4 | `文件路径` | `STRING` | Text |
| Output 5 | `总帧数` | `INT` | Integer |
| Output 6 | `视频时长` | `FLOAT` | Float |

This node can serve as a workflow output.

<a name="node-18"></a>

### 视频信息解析器 🔍

Workflow ID `HAIGC_VideoInfoParser` · Menu `HAIGC工具集/视频剪辑`

![视频信息解析器 🔍 · wiring diagram](../docs-cn/art/node-018.svg)

| Direction | Port or parameter | Type | Values or description |
|:---|:---|:---|:---|
| Required | `video_info` | `HAIGC_VIDEOINFO` | — |
| Output 1 | `宽度` | `INT` | Integer |
| Output 2 | `高度` | `INT` | Integer |
| Output 3 | `帧率` | `FLOAT` | Float |
| Output 4 | `帧数` | `INT` | Integer |
| Output 5 | `时长` | `FLOAT` | Float |

<a name="node-19"></a>

### 视频信息预览 📝

Workflow ID `HAIGC_VideoInfoPreview` · Menu `HAIGC工具集/视频剪辑`

![视频信息预览 📝 · wiring diagram](../docs-cn/art/node-019.svg)

| Direction | Port or parameter | Type | Values or description |
|:---|:---|:---|:---|
| Required | `video_info` | `HAIGC_VIDEOINFO` | — |
| Output 1 | `video_info` | `HAIGC_VIDEOINFO` | — |

This node can serve as a workflow output.

<a name="node-20"></a>

### 视频倒放 🔄

Workflow ID `HAIGC_VideoReverse` · Menu `HAIGC工具集/视频剪辑`

![视频倒放 🔄 · wiring diagram](../docs-cn/art/node-020.svg)

| Direction | Port or parameter | Type | Values or description |
|:---|:---|:---|:---|
| Required | `images` | `IMAGE` | Image batch |
| Required | `视频帧率` | `FLOAT` | 1.0 to 120.0 |
| Output 1 | `视频` | `IMAGE` | Image batch |
| Output 2 | `输出帧数` | `INT` | Integer |
| Output 3 | `输出时长` | `FLOAT` | Float |

[Node index](nodes.md) · [Previous](ports-01.md) · [Next](ports-03.md)
