# HAIGC Toolkit · Node index

[Back to README](../README.en.md) · [简体中文](../docs-cn/nodes.md)

Nodes are grouped by ComfyUI menu. Select a node for its wiring diagram, parameters and outputs. Use the exact `class_type` in API workflows.

Solid lines indicate required inputs and outputs. Dashed lines indicate optional inputs. Diagrams show up to four ports per group. The tables list every port in order.

<details>
<summary>Jump to a menu</summary>

- [HAIGC工具集/图片处理](#group-1) (2)
- [HAIGC工具集/视频剪辑](#group-2) (30)
- [HAIGC工具集/视频处理](#group-3) (4)
- [haigc_toolkit/subtitle](#group-4) (1)

</details>

<a name="group-1"></a>

### HAIGC工具集/图片处理

| Node | Workflow ID (class_type) | Required / optional | Outputs |
|:---|:---|---:|:---|
| [图像批次复制 🔄](ports-01.md#node-1) | `HAIGC_ImageBatchDuplicate` | 3 / 1 | `IMAGE` · `AUDIO` · `INT` |
| [图片批次累积 📦](ports-01.md#node-2) | `HAIGC_ImageAccumulator` | 4 / 1 | `IMAGE` · `INT` |

<a name="group-2"></a>

### HAIGC工具集/视频剪辑

| Node | Workflow ID (class_type) | Required / optional | Outputs |
|:---|:---|---:|:---|
| [关键帧动画 🎬](ports-01.md#node-3) | `HAIGC_VideoKeyframe` | 12 / 0 | `IMAGE` · `INT` · `FLOAT` |
| [分镜识别 🎯](ports-01.md#node-4) | `HAIGC_VideoSceneDetect` | 5 / 1 | `IMAGE` · `STRING` · `INT` |
| [分镜转接 🎬](ports-01.md#node-5) | `HAIGC_VideoSceneSplitter` | 7 / 0 | `IMAGE` |
| [分镜音视频裁剪 🎧](ports-01.md#node-6) | `HAIGC_VideoSceneAVSplit` | 4 / 0 | `IMAGE` · `AUDIO` · `STRING` |
| [加载音频(结束时间) 🎵](ports-01.md#node-7) | `HAIGC_LoadAudioEnd` | 2 / 0 | `AUDIO` · `FLOAT` |
| [加载音频(起始时间) 🎵](ports-01.md#node-8) | `HAIGC_LoadAudioStart` | 2 / 0 | `AUDIO` · `FLOAT` |
| [卡点效果 💥](ports-01.md#node-9) | `HAIGC_VideoBeat` | 6 / 0 | `IMAGE` · `INT` · `FLOAT` |
| [图片插入视频 🖼️](ports-01.md#node-10) | `HAIGC_VideoImageInsert` | 5 / 0 | `IMAGE` · `INT` · `FLOAT` |
| [批量视频保存 💾](ports-02.md#node-11) | `HAIGC_VideoBatchWriter` | 8 / 4 | `STRING` · `INT` |
| [无限循环 ♾️](ports-02.md#node-12) | `HAIGC_VideoSeamlessLoop` | 5 / 0 | `IMAGE` · `INT` · `FLOAT` |
| [淡入淡出 🌅](ports-02.md#node-13) | `HAIGC_VideoFade` | 4 / 0 | `IMAGE` · `INT` · `FLOAT` |
| [画中画 📺](ports-02.md#node-14) | `HAIGC_VideoPiP` | 10 / 0 | `IMAGE` · `INT` · `FLOAT` |
| [画面裁切 ✂️](ports-02.md#node-15) | `HAIGC_VideoCrop` | 6 / 0 | `IMAGE` · `INT` · `FLOAT` |
| [蒙版功能 🎭](ports-02.md#node-16) | `HAIGC_VideoMask` | 29 / 2 | `IMAGE` · `INT` · `FLOAT` |
| [视频保存 💾](ports-02.md#node-17) | `HAIGC_VideoWriter` | 7 / 4 | `IMAGE` · `AUDIO` · `HAIGC_VIDEOINFO` … |
| [视频信息解析器 🔍](ports-02.md#node-18) | `HAIGC_VideoInfoParser` | 1 / 0 | `INT` · `FLOAT` |
| [视频信息预览 📝](ports-02.md#node-19) | `HAIGC_VideoInfoPreview` | 1 / 0 | `HAIGC_VIDEOINFO` |
| [视频倒放 🔄](ports-02.md#node-20) | `HAIGC_VideoReverse` | 2 / 0 | `IMAGE` · `INT` · `FLOAT` |
| [视频剪辑预览 🎬](ports-03.md#node-21) | `HAIGC_VideoPreview` | 4 / 3 | `IMAGE` · `AUDIO` · `HAIGC_VIDEOINFO` … |
| [视频加载器 📂](ports-03.md#node-22) | `HAIGC_VideoLoader` | 5 / 3 | `IMAGE` · `AUDIO` · `HAIGC_VIDEOINFO` |
| [视频变速 🎬](ports-03.md#node-23) | `HAIGC_VideoSpeed` | 6 / 0 | `IMAGE` · `INT` · `FLOAT` |
| [视频循环 🔁](ports-03.md#node-24) | `HAIGC_VideoLoop` | 3 / 0 | `IMAGE` · `INT` · `FLOAT` |
| [视频截取 ✂️](ports-03.md#node-25) | `HAIGC_VideoTrim` | 7 / 1 | `IMAGE` · `AUDIO` · `INT` … |
| [视频拼接 🎞️](ports-03.md#node-26) | `HAIGC_VideoConcat` | 5 / 9 | `IMAGE` · `AUDIO` · `HAIGC_VIDEOINFO` |
| [视频旋转 🔄](ports-03.md#node-27) | `HAIGC_VideoRotate` | 3 / 0 | `IMAGE` · `INT` · `FLOAT` |
| [视频混剪 🎞️](ports-03.md#node-28) | `HAIGC_VideoMontage` | 5 / 2 | `IMAGE` · `INT` · `FLOAT` |
| [视频缩放 📐](ports-03.md#node-29) | `HAIGC_VideoResize` | 5 / 0 | `IMAGE` · `INT` · `FLOAT` |
| [视频翻转 🔀](ports-03.md#node-30) | `HAIGC_VideoFlip` | 3 / 0 | `IMAGE` · `INT` · `FLOAT` |
| [音频匹配视频 🎵](ports-04.md#node-31) | `HAIGC_VideoAudioRepeat` | 4 / 1 | `IMAGE` · `AUDIO` · `INT` … |
| [音频预览剪辑 🎵](ports-04.md#node-32) | `HAIGC_AudioPreview` | 2 / 4 | `AUDIO` |

<a name="group-3"></a>

### HAIGC工具集/视频处理

| Node | Workflow ID (class_type) | Required / optional | Outputs |
|:---|:---|---:|:---|
| [获取视频尾帧 🎞️](ports-04.md#node-33) | `HAIGC_VideoLastFrame` | 4 / 1 | `IMAGE` · `INT` |
| [视频字幕增强版(v2.6) 🎬](ports-04.md#node-34) | `HAIGC_VideoSubtitleEnhanced` | 38 / 0 | `IMAGE` · `FLOAT` |
| [视频字幕时间戳(专业版) ⚡](ports-04.md#node-35) | `HAIGC_VideoSubtitleTimestampPro` | 30 / 5 | `IMAGE` · `FLOAT` |
| [视频拼接过渡 🔗](ports-04.md#node-36) | `HAIGC_VideoTransition` | 7 / 0 | `IMAGE` · `INT` |

<a name="group-4"></a>

### haigc_toolkit/subtitle

| Node | Workflow ID (class_type) | Required / optional | Outputs |
|:---|:---|---:|:---|
| [时间戳文本替换(专业版) 📝](ports-04.md#node-37) | `HAIGC_TimestampTextReplace` | 13 / 0 | `STRING` · `INT` |
