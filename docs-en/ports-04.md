# HAIGC Toolkit · Node reference

[Node index](nodes.md) · [Previous](ports-03.md)

| Node | Workflow ID (class_type) | Required / optional | Outputs |
|:---|:---|---:|:---|
| [音频匹配视频 🎵](#node-31) | `HAIGC_VideoAudioRepeat` | 4 / 1 | `IMAGE` · `AUDIO` · `INT` … |
| [音频预览剪辑 🎵](#node-32) | `HAIGC_AudioPreview` | 2 / 4 | `AUDIO` |
| [获取视频尾帧 🎞️](#node-33) | `HAIGC_VideoLastFrame` | 4 / 1 | `IMAGE` · `INT` |
| [视频字幕增强版(v2.6) 🎬](#node-34) | `HAIGC_VideoSubtitleEnhanced` | 38 / 0 | `IMAGE` · `FLOAT` |
| [视频字幕时间戳(专业版) ⚡](#node-35) | `HAIGC_VideoSubtitleTimestampPro` | 30 / 5 | `IMAGE` · `FLOAT` |
| [视频拼接过渡 🔗](#node-36) | `HAIGC_VideoTransition` | 7 / 0 | `IMAGE` · `INT` |
| [时间戳文本替换(专业版) 📝](#node-37) | `HAIGC_TimestampTextReplace` | 13 / 0 | `STRING` · `INT` |

<a name="node-31"></a>

### 音频匹配视频 🎵

Workflow ID `HAIGC_VideoAudioRepeat` · Menu `HAIGC工具集/视频剪辑`

![音频匹配视频 🎵 · wiring diagram](../docs-cn/art/node-031.svg)

| Direction | Port or parameter | Type | Values or description |
|:---|:---|:---|:---|
| Required | `images` | `IMAGE` | Image batch |
| Required | `音频` | `AUDIO` | Audio |
| Required | `视频帧率` | `FLOAT` | 1.0 to 120.0 |
| Required | `音频处理方式` | `COMBO` | Dropdown |
| Optional | `原视频音频` | `AUDIO` | Audio |
| Output 1 | `视频` | `IMAGE` | Image batch |
| Output 2 | `音频` | `AUDIO` | Audio |
| Output 3 | `输出帧数` | `INT` | Integer |
| Output 4 | `输出时长` | `FLOAT` | Float |

<a name="node-32"></a>

### 音频预览剪辑 🎵

Workflow ID `HAIGC_AudioPreview` · Menu `HAIGC工具集/视频剪辑`

![音频预览剪辑 🎵 · wiring diagram](../docs-cn/art/node-032.svg)

| Direction | Port or parameter | Type | Values or description |
|:---|:---|:---|:---|
| Required | `audio_1` | `AUDIO` | Audio |
| Required | `剪辑模式` | `COMBO` | Dropdown |
| Optional | `audio_2` | `AUDIO` | Audio |
| Optional | `串联输入` | `AUDIO` | Audio |
| Optional | `起始时间` | `FLOAT` | Connected input |
| Optional | `结束时间` | `FLOAT` | Connected input |
| Output 1 | `音频` | `AUDIO` | Audio |
| Output 2 | `仅当前裁剪音频` | `AUDIO` | Audio |

<a name="node-33"></a>

### 获取视频尾帧 🎞️

Workflow ID `HAIGC_VideoLastFrame` · Menu `HAIGC工具集/视频处理`

![获取视频尾帧 🎞️ · wiring diagram](../docs-cn/art/node-033.svg)

| Direction | Port or parameter | Type | Values or description |
|:---|:---|:---|:---|
| Required | `images` | `IMAGE` | Image batch |
| Required | `提取模式` | `COMBO` | Dropdown |
| Required | `帧数N` | `INT` | 1 to 1000 |
| Required | `重复输出次数` | `INT` | 1 to 1000 |
| Optional | `输出帧信息` | `BOOLEAN` | Boolean |
| Output 1 | `尾帧图像` | `IMAGE` | Image batch |
| Output 2 | `总帧数` | `INT` | Integer |
| Output 3 | `提取帧数` | `INT` | Integer |
| Output 4 | `输出帧数` | `INT` | Integer |

<a name="node-34"></a>

### 视频字幕增强版(v2.6) 🎬

Workflow ID `HAIGC_VideoSubtitleEnhanced` · Menu `HAIGC工具集/视频处理`

![视频字幕增强版(v2.6) 🎬 · wiring diagram](../docs-cn/art/node-034.svg)

| Direction | Port or parameter | Type | Values or description |
|:---|:---|:---|:---|
| Required | `images` | `IMAGE` | Image batch |
| Required | `字幕文本` | `STRING` | Text |
| Required | `字体选择` | `COMBO` | Dropdown |
| Required | `字体大小` | `INT` | 12 to 300 |
| Required | `最大行数` | `INT` | 1 to 10 |
| Required | `字体粗细` | `COMBO` | Dropdown |
| Required | `字体颜色` | `STRING` | Text |
| Required | `不透明度` | `FLOAT` | 0.0 to 1.0 |
| Required | `描边大小` | `INT` | 0 to 50 |
| Required | `描边颜色` | `STRING` | Text |
| Required | `描边位置` | `COMBO` | Dropdown |
| Required | `描边不透明度` | `FLOAT` | 0.0 to 1.0 |
| Required | `投影角度` | `INT` | 0 to 360 |
| Required | `投影距离` | `INT` | 0 to 100 |
| Required | `投影强度` | `FLOAT` | 0.0 to 1.0 |
| Required | `投影模糊` | `INT` | 0 to 30 |
| Required | `位置预设` | `COMBO` | Dropdown |
| Required | `文字对齐` | `COMBO` | Dropdown |
| Required | `位置X百分比` | `FLOAT` | 0.0 to 100.0 |
| Required | `位置Y百分比` | `FLOAT` | 0.0 to 100.0 |
| Required | `排版方向` | `COMBO` | Dropdown |
| Required | `字体角度` | `INT` | -180 to 180 |
| Required | `渐变效果` | `COMBO` | Dropdown |
| Required | `渐变开头颜色` | `STRING` | Text |
| Required | `渐变中间颜色` | `STRING` | Text |
| Required | `渐变末尾颜色` | `STRING` | Text |
| Required | `渐变过渡强度` | `FLOAT` | 0.0 to 2.0 |
| Required | `动效类型` | `COMBO` | Dropdown |
| Required | `动效强度` | `FLOAT` | 0.1 to 3.0 |
| Required | `动效时长` | `FLOAT` | 0.01 to 300.0 |
| Required | `动效速度调节` | `FLOAT` | 0.1 to 5.0 |
| Required | `开始时间` | `FLOAT` | 0.0 to 3600.0 |
| Required | `结束时间` | `FLOAT` | 0.0 to 3600.0 |
| Required | `时间单位` | `COMBO` | Dropdown |
| Required | `视频帧率` | `FLOAT` | 1.0 to 120.0 |
| Required | `字间距` | `INT` | -50 to 200 |
| Required | `去除标点符号` | `COMBO` | Dropdown |
| Required | `限定在画布内` | `COMBO` | Dropdown |
| Output 1 | `图像` | `IMAGE` | Image batch |
| Output 2 | `开始时间` | `FLOAT` | Float |
| Output 3 | `结束时间` | `FLOAT` | Float |

<a name="node-35"></a>

### 视频字幕时间戳(专业版) ⚡

Workflow ID `HAIGC_VideoSubtitleTimestampPro` · Menu `HAIGC工具集/视频处理`

![视频字幕时间戳(专业版) ⚡ · wiring diagram](../docs-cn/art/node-035.svg)

| Direction | Port or parameter | Type | Values or description |
|:---|:---|:---|:---|
| Required | `images` | `IMAGE` | Image batch |
| Required | `字幕格式` | `COMBO` | Dropdown |
| Required | `字幕内容` | `STRING` | Text |
| Required | `视频帧率` | `FLOAT` | 1.0 to 120.0 |
| Required | `开始时间` | `FLOAT` | 0.0 to 3600.0 |
| Required | `结束时间` | `FLOAT` | 0.0 to 3600.0 |
| Required | `每段显示时长` | `FLOAT` | 0.1 to 60.0 |
| Required | `字幕间隔` | `FLOAT` | 0.0 to 10.0 |
| Required | `字体选择` | `COMBO` | Dropdown |
| Required | `字体大小` | `INT` | 12 to 300 |
| Required | `最大行数` | `INT` | 1 to 10 |
| Required | `字体粗细` | `COMBO` | Dropdown |
| Required | `字体颜色` | `STRING` | Text |
| Required | `描边大小` | `INT` | 0 to 50 |
| Required | `描边颜色` | `STRING` | Text |
| Required | `不透明度` | `FLOAT` | 0.0 to 1.0 |
| Required | `投影角度` | `INT` | 0 to 360 |
| Required | `投影距离` | `INT` | 0 to 100 |
| Required | `投影强度` | `FLOAT` | 0.0 to 1.0 |
| Required | `投影模糊` | `INT` | 0 to 30 |
| Required | `位置预设` | `COMBO` | Dropdown |
| Required | `位置X百分比` | `FLOAT` | 0.0 to 100.0 |
| Required | `位置Y百分比` | `FLOAT` | 0.0 to 100.0 |
| Required | `对齐方式` | `COMBO` | Dropdown |
| Required | `动画特效` | `COMBO` | Dropdown |
| Required | `特效强度` | `FLOAT` | 0.1 to 3.0 |
| Required | `特效时长` | `FLOAT` | 0.0 to 5.0 |
| Required | `滚动速度` | `FLOAT` | 10.0 to 500.0 |
| Required | `去除符号` | `COMBO` | Dropdown |
| Required | `限定在画布内` | `COMBO` | Dropdown |
| Optional | `渐变色数量` | `COMBO` | Dropdown |
| Optional | `渐变色1` | `STRING` | Text |
| Optional | `渐变色2` | `STRING` | Text |
| Optional | `渐变色3` | `STRING` | Text |
| Optional | `渐变方向` | `COMBO` | Dropdown |
| Output 1 | `图像` | `IMAGE` | Image batch |
| Output 2 | `开始时间` | `FLOAT` | Float |
| Output 3 | `结束时间` | `FLOAT` | Float |

<a name="node-36"></a>

### 视频拼接过渡 🔗

Workflow ID `HAIGC_VideoTransition` · Menu `HAIGC工具集/视频处理`

![视频拼接过渡 🔗 · wiring diagram](../docs-cn/art/node-036.svg)

| Direction | Port or parameter | Type | Values or description |
|:---|:---|:---|:---|
| Required | `视频A` | `IMAGE` | Image batch |
| Required | `视频B` | `IMAGE` | Image batch |
| Required | `过渡类型` | `COMBO` | Dropdown |
| Required | `过渡时长帧数` | `INT` | 1 to 300 |
| Required | `过渡位置` | `COMBO` | Dropdown |
| Required | `缓动函数` | `COMBO` | Dropdown |
| Required | `边缘羽化` | `INT` | 0 to 100 |
| Output 1 | `合成视频` | `IMAGE` | Image batch |
| Output 2 | `总帧数` | `INT` | Integer |

<a name="node-37"></a>

### 时间戳文本替换(专业版) 📝

Workflow ID `HAIGC_TimestampTextReplace` · Menu `haigc_toolkit/subtitle`

![时间戳文本替换(专业版) 📝 · wiring diagram](../docs-cn/art/node-037.svg)

| Direction | Port or parameter | Type | Values or description |
|:---|:---|:---|:---|
| Required | `时间戳文本` | `STRING` | Text |
| Required | `时间戳格式` | `COMBO` | Dropdown |
| Required | `替换模式` | `COMBO` | Dropdown |
| Required | `替换文本` | `STRING` | Text |
| Required | `关键字_正则` | `STRING` | Text |
| Required | `指定段落索引` | `STRING` | Text |
| Required | `文本增强选项` | `COMBO` | Dropdown |
| Required | `前缀_后缀内容` | `STRING` | Text |
| Required | `智能分段策略` | `COMBO` | Dropdown |
| Required | `保留空行` | `COMBO` | Dropdown |
| Required | `自动去除多余空格` | `COMBO` | Dropdown |
| Required | `输出格式` | `COMBO` | Dropdown |
| Required | `显示详细日志` | `COMBO` | Dropdown |
| Output 1 | `处理后的时间戳文本` | `STRING` | Text |
| Output 2 | `处理报告` | `STRING` | Text |
| Output 3 | `段落数` | `INT` | Integer |

[Node index](nodes.md) · [Previous](ports-03.md)
