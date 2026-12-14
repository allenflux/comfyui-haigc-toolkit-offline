# comfyui\_haigc\_toolkit · 接线图册

[返回节点索引](../README.md#catalog)　·　[上一页](ports-03.md)

| 节点接线图 | 工作流 class_type | 必填 / 可选 | 输出类型 |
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

工作流标识 `HAIGC_VideoAudioRepeat`　·　菜单 `HAIGC工具集/视频剪辑`

```mermaid
flowchart LR
    N["音频匹配视频"]
    A["images · IMAGE<br/>音频 · AUDIO<br/>视频帧率 · FLOAT<br/>音频处理方式 · COMBO"] -->|必填| N
    B["原视频音频 · AUDIO"] -->|可选| N
    N -->|输出| Z["视频 · IMAGE<br/>音频 · AUDIO<br/>输出帧数 · INT<br/>输出时长 · FLOAT"]
    style N fill:#ede9fe,stroke:#8b5cf6,color:#4c1d95
    style A fill:#e0f2fe,stroke:#0284c7,color:#0c4a6e
    style B fill:#fef3c7,stroke:#d97706,color:#78350f
    style Z fill:#ccfbf1,stroke:#0d9488,color:#134e4a
```

| 方向 | 端口或参数 | 数据类型 | 说明或取值 |
|:---|:---|:---|:---|
| 必填 | `images` | `IMAGE` | 图像批次 |
| 必填 | `音频` | `AUDIO` | 音频 |
| 必填 | `视频帧率` | `FLOAT` | 1.0 ～ 120.0 |
| 必填 | `音频处理方式` | `COMBO` | 下拉选项 |
| 可选 | `原视频音频` | `AUDIO` | 音频 |
| 输出 1 | `视频` | `IMAGE` | 图像批次 |
| 输出 2 | `音频` | `AUDIO` | 音频 |
| 输出 3 | `输出帧数` | `INT` | 整数 |
| 输出 4 | `输出时长` | `FLOAT` | 浮点数 |

<a name="node-32"></a>

### 音频预览剪辑 🎵

工作流标识 `HAIGC_AudioPreview`　·　菜单 `HAIGC工具集/视频剪辑`

```mermaid
flowchart LR
    N["音频预览剪辑"]
    A["audio_1 · AUDIO<br/>剪辑模式 · COMBO"] -->|必填| N
    B["audio_2 · AUDIO<br/>串联输入 · AUDIO<br/>起始时间 · FLOAT<br/>结束时间 · FLOAT"] -->|可选| N
    N -->|输出| Z["音频 · AUDIO<br/>仅当前裁剪音频 · AUDIO"]
    style N fill:#ede9fe,stroke:#8b5cf6,color:#4c1d95
    style A fill:#e0f2fe,stroke:#0284c7,color:#0c4a6e
    style B fill:#fef3c7,stroke:#d97706,color:#78350f
    style Z fill:#ccfbf1,stroke:#0d9488,color:#134e4a
```

| 方向 | 端口或参数 | 数据类型 | 说明或取值 |
|:---|:---|:---|:---|
| 必填 | `audio_1` | `AUDIO` | 音频 |
| 必填 | `剪辑模式` | `COMBO` | 下拉选项 |
| 可选 | `audio_2` | `AUDIO` | 音频 |
| 可选 | `串联输入` | `AUDIO` | 音频 |
| 可选 | `起始时间` | `FLOAT` | 接线输入 |
| 可选 | `结束时间` | `FLOAT` | 接线输入 |
| 输出 1 | `音频` | `AUDIO` | 音频 |
| 输出 2 | `仅当前裁剪音频` | `AUDIO` | 音频 |

<a name="node-33"></a>

### 获取视频尾帧 🎞️

工作流标识 `HAIGC_VideoLastFrame`　·　菜单 `HAIGC工具集/视频处理`

```mermaid
flowchart LR
    N["获取视频尾帧"]
    A["images · IMAGE<br/>提取模式 · COMBO<br/>帧数N · INT<br/>重复输出次数 · INT"] -->|必填| N
    B["输出帧信息 · BOOLEAN"] -->|可选| N
    N -->|输出| Z["尾帧图像 · IMAGE<br/>总帧数 · INT<br/>提取帧数 · INT<br/>输出帧数 · INT"]
    style N fill:#ede9fe,stroke:#8b5cf6,color:#4c1d95
    style A fill:#e0f2fe,stroke:#0284c7,color:#0c4a6e
    style B fill:#fef3c7,stroke:#d97706,color:#78350f
    style Z fill:#ccfbf1,stroke:#0d9488,color:#134e4a
```

| 方向 | 端口或参数 | 数据类型 | 说明或取值 |
|:---|:---|:---|:---|
| 必填 | `images` | `IMAGE` | 图像批次 |
| 必填 | `提取模式` | `COMBO` | 下拉选项 |
| 必填 | `帧数N` | `INT` | 1 ～ 1000 |
| 必填 | `重复输出次数` | `INT` | 1 ～ 1000 |
| 可选 | `输出帧信息` | `BOOLEAN` | 布尔值 |
| 输出 1 | `尾帧图像` | `IMAGE` | 图像批次 |
| 输出 2 | `总帧数` | `INT` | 整数 |
| 输出 3 | `提取帧数` | `INT` | 整数 |
| 输出 4 | `输出帧数` | `INT` | 整数 |

<a name="node-34"></a>

### 视频字幕增强版(v2.6) 🎬

工作流标识 `HAIGC_VideoSubtitleEnhanced`　·　菜单 `HAIGC工具集/视频处理`

```mermaid
flowchart LR
    N["视频字幕增强版(v2.6)"]
    A["images · IMAGE<br/>字幕文本 · STRING<br/>字体选择 · COMBO<br/>字体大小 · INT<br/>另有 34 项"] -->|必填| N
    N -->|输出| Z["图像 · IMAGE<br/>开始时间 · FLOAT<br/>结束时间 · FLOAT"]
    style N fill:#ede9fe,stroke:#8b5cf6,color:#4c1d95
    style A fill:#e0f2fe,stroke:#0284c7,color:#0c4a6e
    style Z fill:#ccfbf1,stroke:#0d9488,color:#134e4a
```

| 方向 | 端口或参数 | 数据类型 | 说明或取值 |
|:---|:---|:---|:---|
| 必填 | `images` | `IMAGE` | 图像批次 |
| 必填 | `字幕文本` | `STRING` | 文本 |
| 必填 | `字体选择` | `COMBO` | 下拉选项 |
| 必填 | `字体大小` | `INT` | 12 ～ 300 |
| 必填 | `最大行数` | `INT` | 1 ～ 10 |
| 必填 | `字体粗细` | `COMBO` | 下拉选项 |
| 必填 | `字体颜色` | `STRING` | 文本 |
| 必填 | `不透明度` | `FLOAT` | 0.0 ～ 1.0 |
| 必填 | `描边大小` | `INT` | 0 ～ 50 |
| 必填 | `描边颜色` | `STRING` | 文本 |
| 必填 | `描边位置` | `COMBO` | 下拉选项 |
| 必填 | `描边不透明度` | `FLOAT` | 0.0 ～ 1.0 |
| 必填 | `投影角度` | `INT` | 0 ～ 360 |
| 必填 | `投影距离` | `INT` | 0 ～ 100 |
| 必填 | `投影强度` | `FLOAT` | 0.0 ～ 1.0 |
| 必填 | `投影模糊` | `INT` | 0 ～ 30 |
| 必填 | `位置预设` | `COMBO` | 下拉选项 |
| 必填 | `文字对齐` | `COMBO` | 下拉选项 |
| 必填 | `位置X百分比` | `FLOAT` | 0.0 ～ 100.0 |
| 必填 | `位置Y百分比` | `FLOAT` | 0.0 ～ 100.0 |
| 必填 | `排版方向` | `COMBO` | 下拉选项 |
| 必填 | `字体角度` | `INT` | -180 ～ 180 |
| 必填 | `渐变效果` | `COMBO` | 下拉选项 |
| 必填 | `渐变开头颜色` | `STRING` | 文本 |
| 必填 | `渐变中间颜色` | `STRING` | 文本 |
| 必填 | `渐变末尾颜色` | `STRING` | 文本 |
| 必填 | `渐变过渡强度` | `FLOAT` | 0.0 ～ 2.0 |
| 必填 | `动效类型` | `COMBO` | 下拉选项 |
| 必填 | `动效强度` | `FLOAT` | 0.1 ～ 3.0 |
| 必填 | `动效时长` | `FLOAT` | 0.01 ～ 300.0 |
| 必填 | `动效速度调节` | `FLOAT` | 0.1 ～ 5.0 |
| 必填 | `开始时间` | `FLOAT` | 0.0 ～ 3600.0 |
| 必填 | `结束时间` | `FLOAT` | 0.0 ～ 3600.0 |
| 必填 | `时间单位` | `COMBO` | 下拉选项 |
| 必填 | `视频帧率` | `FLOAT` | 1.0 ～ 120.0 |
| 必填 | `字间距` | `INT` | -50 ～ 200 |
| 必填 | `去除标点符号` | `COMBO` | 下拉选项 |
| 必填 | `限定在画布内` | `COMBO` | 下拉选项 |
| 输出 1 | `图像` | `IMAGE` | 图像批次 |
| 输出 2 | `开始时间` | `FLOAT` | 浮点数 |
| 输出 3 | `结束时间` | `FLOAT` | 浮点数 |

<a name="node-35"></a>

### 视频字幕时间戳(专业版) ⚡

工作流标识 `HAIGC_VideoSubtitleTimestampPro`　·　菜单 `HAIGC工具集/视频处理`

```mermaid
flowchart LR
    N["视频字幕时间戳(专业版)"]
    A["images · IMAGE<br/>字幕格式 · COMBO<br/>字幕内容 · STRING<br/>视频帧率 · FLOAT<br/>另有 26 项"] -->|必填| N
    B["渐变色数量 · COMBO<br/>渐变色1 · STRING<br/>渐变色2 · STRING<br/>渐变色3 · STRING<br/>另有 1 项"] -->|可选| N
    N -->|输出| Z["图像 · IMAGE<br/>开始时间 · FLOAT<br/>结束时间 · FLOAT"]
    style N fill:#ede9fe,stroke:#8b5cf6,color:#4c1d95
    style A fill:#e0f2fe,stroke:#0284c7,color:#0c4a6e
    style B fill:#fef3c7,stroke:#d97706,color:#78350f
    style Z fill:#ccfbf1,stroke:#0d9488,color:#134e4a
```

| 方向 | 端口或参数 | 数据类型 | 说明或取值 |
|:---|:---|:---|:---|
| 必填 | `images` | `IMAGE` | 图像批次 |
| 必填 | `字幕格式` | `COMBO` | 下拉选项 |
| 必填 | `字幕内容` | `STRING` | 文本 |
| 必填 | `视频帧率` | `FLOAT` | 1.0 ～ 120.0 |
| 必填 | `开始时间` | `FLOAT` | 0.0 ～ 3600.0 |
| 必填 | `结束时间` | `FLOAT` | 0.0 ～ 3600.0 |
| 必填 | `每段显示时长` | `FLOAT` | 0.1 ～ 60.0 |
| 必填 | `字幕间隔` | `FLOAT` | 0.0 ～ 10.0 |
| 必填 | `字体选择` | `COMBO` | 下拉选项 |
| 必填 | `字体大小` | `INT` | 12 ～ 300 |
| 必填 | `最大行数` | `INT` | 1 ～ 10 |
| 必填 | `字体粗细` | `COMBO` | 下拉选项 |
| 必填 | `字体颜色` | `STRING` | 文本 |
| 必填 | `描边大小` | `INT` | 0 ～ 50 |
| 必填 | `描边颜色` | `STRING` | 文本 |
| 必填 | `不透明度` | `FLOAT` | 0.0 ～ 1.0 |
| 必填 | `投影角度` | `INT` | 0 ～ 360 |
| 必填 | `投影距离` | `INT` | 0 ～ 100 |
| 必填 | `投影强度` | `FLOAT` | 0.0 ～ 1.0 |
| 必填 | `投影模糊` | `INT` | 0 ～ 30 |
| 必填 | `位置预设` | `COMBO` | 下拉选项 |
| 必填 | `位置X百分比` | `FLOAT` | 0.0 ～ 100.0 |
| 必填 | `位置Y百分比` | `FLOAT` | 0.0 ～ 100.0 |
| 必填 | `对齐方式` | `COMBO` | 下拉选项 |
| 必填 | `动画特效` | `COMBO` | 下拉选项 |
| 必填 | `特效强度` | `FLOAT` | 0.1 ～ 3.0 |
| 必填 | `特效时长` | `FLOAT` | 0.0 ～ 5.0 |
| 必填 | `滚动速度` | `FLOAT` | 10.0 ～ 500.0 |
| 必填 | `去除符号` | `COMBO` | 下拉选项 |
| 必填 | `限定在画布内` | `COMBO` | 下拉选项 |
| 可选 | `渐变色数量` | `COMBO` | 下拉选项 |
| 可选 | `渐变色1` | `STRING` | 文本 |
| 可选 | `渐变色2` | `STRING` | 文本 |
| 可选 | `渐变色3` | `STRING` | 文本 |
| 可选 | `渐变方向` | `COMBO` | 下拉选项 |
| 输出 1 | `图像` | `IMAGE` | 图像批次 |
| 输出 2 | `开始时间` | `FLOAT` | 浮点数 |
| 输出 3 | `结束时间` | `FLOAT` | 浮点数 |

<a name="node-36"></a>

### 视频拼接过渡 🔗

工作流标识 `HAIGC_VideoTransition`　·　菜单 `HAIGC工具集/视频处理`

```mermaid
flowchart LR
    N["视频拼接过渡"]
    A["视频A · IMAGE<br/>视频B · IMAGE<br/>过渡类型 · COMBO<br/>过渡时长帧数 · INT<br/>另有 3 项"] -->|必填| N
    N -->|输出| Z["合成视频 · IMAGE<br/>总帧数 · INT"]
    style N fill:#ede9fe,stroke:#8b5cf6,color:#4c1d95
    style A fill:#e0f2fe,stroke:#0284c7,color:#0c4a6e
    style Z fill:#ccfbf1,stroke:#0d9488,color:#134e4a
```

| 方向 | 端口或参数 | 数据类型 | 说明或取值 |
|:---|:---|:---|:---|
| 必填 | `视频A` | `IMAGE` | 图像批次 |
| 必填 | `视频B` | `IMAGE` | 图像批次 |
| 必填 | `过渡类型` | `COMBO` | 下拉选项 |
| 必填 | `过渡时长帧数` | `INT` | 1 ～ 300 |
| 必填 | `过渡位置` | `COMBO` | 下拉选项 |
| 必填 | `缓动函数` | `COMBO` | 下拉选项 |
| 必填 | `边缘羽化` | `INT` | 0 ～ 100 |
| 输出 1 | `合成视频` | `IMAGE` | 图像批次 |
| 输出 2 | `总帧数` | `INT` | 整数 |

<a name="node-37"></a>

### 时间戳文本替换(专业版) 📝

工作流标识 `HAIGC_TimestampTextReplace`　·　菜单 `haigc_toolkit/subtitle`

```mermaid
flowchart LR
    N["时间戳文本替换(专业版)"]
    A["时间戳文本 · STRING<br/>时间戳格式 · COMBO<br/>替换模式 · COMBO<br/>替换文本 · STRING<br/>另有 9 项"] -->|必填| N
    N -->|输出| Z["处理后的时间戳文本 · STRING<br/>处理报告 · STRING<br/>段落数 · INT"]
    style N fill:#ede9fe,stroke:#8b5cf6,color:#4c1d95
    style A fill:#e0f2fe,stroke:#0284c7,color:#0c4a6e
    style Z fill:#ccfbf1,stroke:#0d9488,color:#134e4a
```

| 方向 | 端口或参数 | 数据类型 | 说明或取值 |
|:---|:---|:---|:---|
| 必填 | `时间戳文本` | `STRING` | 文本 |
| 必填 | `时间戳格式` | `COMBO` | 下拉选项 |
| 必填 | `替换模式` | `COMBO` | 下拉选项 |
| 必填 | `替换文本` | `STRING` | 文本 |
| 必填 | `关键字_正则` | `STRING` | 文本 |
| 必填 | `指定段落索引` | `STRING` | 文本 |
| 必填 | `文本增强选项` | `COMBO` | 下拉选项 |
| 必填 | `前缀_后缀内容` | `STRING` | 文本 |
| 必填 | `智能分段策略` | `COMBO` | 下拉选项 |
| 必填 | `保留空行` | `COMBO` | 下拉选项 |
| 必填 | `自动去除多余空格` | `COMBO` | 下拉选项 |
| 必填 | `输出格式` | `COMBO` | 下拉选项 |
| 必填 | `显示详细日志` | `COMBO` | 下拉选项 |
| 输出 1 | `处理后的时间戳文本` | `STRING` | 文本 |
| 输出 2 | `处理报告` | `STRING` | 文本 |
| 输出 3 | `段落数` | `INT` | 整数 |

[返回节点索引](../README.md#catalog)　·　[上一页](ports-03.md)
