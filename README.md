<h1 align="center"><img width="100%" src="docs-cn/art/header.svg" alt="HAIGC Toolkit · 按顺序拼接视频片段并提取音轨"></h1>

<p align="center"><a href="#catalog"><img src="docs-cn/art/catalog.svg" alt="节点索引" width="144"></a>　<a href="#install"><img src="docs-cn/art/setup.svg" alt="安装指南" width="144"></a>　<a href="https://github.com/allenflux/comfyui-workflow-checks/blob/main/workflows/040-duplicate-batch.json"><img src="docs-cn/art/example.svg" alt="示例工作流" width="144"></a></p>

在工作流中加载、裁剪、拼接和循环播放视频片段，并检查帧信息与音轨。可取前一段的尾帧作为下一段的参考画面，再为片段添加淡入淡出效果。

## 使用示例

![接入两段视频 → 统一画幅与帧率 → 按输入顺序拼接 → 取出画面与音轨](docs-cn/art/workflow.svg)

<a name="install"></a>

## 安装与定位

接口参考版本 **1.0.6**　·　**37** 个节点　·　部署基线 **Linux x86_64 / Python 3.12 / ComfyUI 0.48.1**

配置好对应的 Registry 后，执行以下命令。`--no-deps` 会跳过依赖安装，运行时使用镜像和包内提供的依赖。

```bash
comfy node install comfyui-haigc-toolkit-offline@1.0.6 --mode local --no-deps --exit-on-fail
```

重启 ComfyUI 后，在画布上双击并搜索 **图像批次复制 🔄**。导入 API 工作流时，用下表中的 `class_type` 核对节点标识。

<a name="catalog"></a>

## 节点索引

点击节点名查看接线图。实线表示必填输入或输出，虚线表示可选输入。`COMBO` 表示下拉选择。端口较多时，图中每组展示前四项，完整顺序见图下方的表格。

| 节点接线图 | 工作流 class_type | 必填 / 可选 | 输出类型 |
|:---|:---|---:|:---|
| [图像批次复制 🔄](docs-cn/ports-01.md#node-1) | `HAIGC_ImageBatchDuplicate` | 3 / 1 | `IMAGE` · `AUDIO` · `INT` |
| [图片批次累积 📦](docs-cn/ports-01.md#node-2) | `HAIGC_ImageAccumulator` | 4 / 1 | `IMAGE` · `INT` |
| [关键帧动画 🎬](docs-cn/ports-01.md#node-3) | `HAIGC_VideoKeyframe` | 12 / 0 | `IMAGE` · `INT` · `FLOAT` |
| [分镜识别 🎯](docs-cn/ports-01.md#node-4) | `HAIGC_VideoSceneDetect` | 5 / 1 | `IMAGE` · `STRING` · `INT` |
| [分镜转接 🎬](docs-cn/ports-01.md#node-5) | `HAIGC_VideoSceneSplitter` | 7 / 0 | `IMAGE` |
| [分镜音视频裁剪 🎧](docs-cn/ports-01.md#node-6) | `HAIGC_VideoSceneAVSplit` | 4 / 0 | `IMAGE` · `AUDIO` · `STRING` |
| [加载音频(结束时间) 🎵](docs-cn/ports-01.md#node-7) | `HAIGC_LoadAudioEnd` | 2 / 0 | `AUDIO` · `FLOAT` |
| [加载音频(起始时间) 🎵](docs-cn/ports-01.md#node-8) | `HAIGC_LoadAudioStart` | 2 / 0 | `AUDIO` · `FLOAT` |
| [卡点效果 💥](docs-cn/ports-01.md#node-9) | `HAIGC_VideoBeat` | 6 / 0 | `IMAGE` · `INT` · `FLOAT` |
| [图片插入视频 🖼️](docs-cn/ports-01.md#node-10) | `HAIGC_VideoImageInsert` | 5 / 0 | `IMAGE` · `INT` · `FLOAT` |
| [批量视频保存 💾](docs-cn/ports-02.md#node-11) | `HAIGC_VideoBatchWriter` | 8 / 4 | `STRING` · `INT` |
| [无限循环 ♾️](docs-cn/ports-02.md#node-12) | `HAIGC_VideoSeamlessLoop` | 5 / 0 | `IMAGE` · `INT` · `FLOAT` |
| [淡入淡出 🌅](docs-cn/ports-02.md#node-13) | `HAIGC_VideoFade` | 4 / 0 | `IMAGE` · `INT` · `FLOAT` |
| [画中画 📺](docs-cn/ports-02.md#node-14) | `HAIGC_VideoPiP` | 10 / 0 | `IMAGE` · `INT` · `FLOAT` |
| [画面裁切 ✂️](docs-cn/ports-02.md#node-15) | `HAIGC_VideoCrop` | 6 / 0 | `IMAGE` · `INT` · `FLOAT` |
| [蒙版功能 🎭](docs-cn/ports-02.md#node-16) | `HAIGC_VideoMask` | 29 / 2 | `IMAGE` · `INT` · `FLOAT` |
| [视频保存 💾](docs-cn/ports-02.md#node-17) | `HAIGC_VideoWriter` | 7 / 4 | `IMAGE` · `AUDIO` · `HAIGC_VIDEOINFO` … |
| [视频信息解析器 🔍](docs-cn/ports-02.md#node-18) | `HAIGC_VideoInfoParser` | 1 / 0 | `INT` · `FLOAT` |
| [视频信息预览 📝](docs-cn/ports-02.md#node-19) | `HAIGC_VideoInfoPreview` | 1 / 0 | `HAIGC_VIDEOINFO` |
| [视频倒放 🔄](docs-cn/ports-02.md#node-20) | `HAIGC_VideoReverse` | 2 / 0 | `IMAGE` · `INT` · `FLOAT` |
| [视频剪辑预览 🎬](docs-cn/ports-03.md#node-21) | `HAIGC_VideoPreview` | 4 / 3 | `IMAGE` · `AUDIO` · `HAIGC_VIDEOINFO` … |
| [视频加载器 📂](docs-cn/ports-03.md#node-22) | `HAIGC_VideoLoader` | 5 / 3 | `IMAGE` · `AUDIO` · `HAIGC_VIDEOINFO` |
| [视频变速 🎬](docs-cn/ports-03.md#node-23) | `HAIGC_VideoSpeed` | 6 / 0 | `IMAGE` · `INT` · `FLOAT` |
| [视频循环 🔁](docs-cn/ports-03.md#node-24) | `HAIGC_VideoLoop` | 3 / 0 | `IMAGE` · `INT` · `FLOAT` |
| [视频截取 ✂️](docs-cn/ports-03.md#node-25) | `HAIGC_VideoTrim` | 7 / 1 | `IMAGE` · `AUDIO` · `INT` … |
| [视频拼接 🎞️](docs-cn/ports-03.md#node-26) | `HAIGC_VideoConcat` | 5 / 9 | `IMAGE` · `AUDIO` · `HAIGC_VIDEOINFO` |
| [视频旋转 🔄](docs-cn/ports-03.md#node-27) | `HAIGC_VideoRotate` | 3 / 0 | `IMAGE` · `INT` · `FLOAT` |
| [视频混剪 🎞️](docs-cn/ports-03.md#node-28) | `HAIGC_VideoMontage` | 5 / 2 | `IMAGE` · `INT` · `FLOAT` |
| [视频缩放 📐](docs-cn/ports-03.md#node-29) | `HAIGC_VideoResize` | 5 / 0 | `IMAGE` · `INT` · `FLOAT` |
| [视频翻转 🔀](docs-cn/ports-03.md#node-30) | `HAIGC_VideoFlip` | 3 / 0 | `IMAGE` · `INT` · `FLOAT` |
| [音频匹配视频 🎵](docs-cn/ports-04.md#node-31) | `HAIGC_VideoAudioRepeat` | 4 / 1 | `IMAGE` · `AUDIO` · `INT` … |
| [音频预览剪辑 🎵](docs-cn/ports-04.md#node-32) | `HAIGC_AudioPreview` | 2 / 4 | `AUDIO` |
| [获取视频尾帧 🎞️](docs-cn/ports-04.md#node-33) | `HAIGC_VideoLastFrame` | 4 / 1 | `IMAGE` · `INT` |
| [视频字幕增强版(v2.6) 🎬](docs-cn/ports-04.md#node-34) | `HAIGC_VideoSubtitleEnhanced` | 38 / 0 | `IMAGE` · `FLOAT` |
| [视频字幕时间戳(专业版) ⚡](docs-cn/ports-04.md#node-35) | `HAIGC_VideoSubtitleTimestampPro` | 30 / 5 | `IMAGE` · `FLOAT` |
| [视频拼接过渡 🔗](docs-cn/ports-04.md#node-36) | `HAIGC_VideoTransition` | 7 / 0 | `IMAGE` · `INT` |
| [时间戳文本替换(专业版) 📝](docs-cn/ports-04.md#node-37) | `HAIGC_TimestampTextReplace` | 13 / 0 | `STRING` · `INT` |

## 参考资料

[打包说明](PACKAGING.md)　 / 　[许可协议](LICENSE)　 / 　[原版说明](#original)

<a name="original"></a>

## 原版说明

<details>
<summary>展开查看原有文档、来源与版本说明</summary>

# comfyui-haigc-toolkit-offline

Offline-ready, memory-guarded repackaging of [comfyui_haigc_toolkit](https://github.com/HAIGC/comfyui_haigc_toolkit.git) (`unknown`) for air-gapped ComfyUI deployments and memory-bounded containers.

## Offline & Stability Hardening

- **Preflight RAM/VRAM OOM protection (`_offline_memory.py`)**: Guards large (`>= 64 MiB`) tensor allocations, concatenations, upscales, and batch repeats inside ComfyUI node classes (`115` guarded call sites) via ComfyUI's `comfy.memory_management.check_cpu_allocation` (with cgroup v2/v1 fallback) and GPU free VRAM budget.
- **Zero startup/runtime pip installs**: Removed `install.py` / `requirements.txt` (`dependencies = []` in `pyproject.toml`) and neutralized `0` runtime pip call(s).
- **Offline-first model loading**: Enforced signature-safe `local_files_only=True` on `0` HuggingFace loader/download call(s) (overridable with `COMFYUI_OFFLINE_ALLOW_DOWNLOAD=1`).
- **CPU-only & headless safety**: Guarded `6` `torch.cuda.empty_cache()` call(s) and `0` top-level `PromptServer.instance` reference(s).
- **Local static assets**: all local / no remote runtime assets; stripped `0` remote `<img>` tag(s) from node descriptions.
- **Built-in offline fallbacks**: none required.


</details>
