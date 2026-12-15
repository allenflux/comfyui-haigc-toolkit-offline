# HAIGC Toolkit

简体中文 · [English](README.en.md)

## 简介

在工作流中加载、裁剪、拼接和循环播放视频片段，并检查帧信息与音轨。

**主要功能**

- 一次拼接最多十段视频
- 统一目标宽高、帧率与缩放方式
- 分别输出画面、音频和视频信息

<a name="catalog"></a>

[查看全部 37 个节点及接线图](docs-cn/nodes.md)

## 示例

<details>
<summary>拼接视频并提取音轨</summary>

拼接前先统一各段视频的画幅和帧率，按输入顺序连接片段并提取音轨。制作连续镜头时，还可取前一段的尾帧作为下一段的参考图。

相关节点　[视频加载器 📂](docs-cn/ports-03.md#node-22) · [视频拼接 🎞️](docs-cn/ports-03.md#node-26)

![拼接视频并提取音轨](docs-cn/art/workflow.svg)

![视频加载器 📂 接线图](docs-cn/art/node-022.svg)

</details>

<details>
<summary>顺序复制图像批次</summary>

将包含 `2` 张图的批次按原顺序复制 `3` 次，读取图像总数。

示例节点　[图像批次复制 🔄](docs-cn/ports-01.md#node-1)

![顺序复制图像批次](docs-cn/art/node-001.svg)

</details>

## ComfyUI 工作流

[顺序复制图像批次 · API JSON](https://github.com/allenflux/comfyui-workflow-checks/blob/main/workflows/040-duplicate-batch.json)

预览文本应包含 `6`。

<a name="install"></a>

## 安装

先安装 [ComfyUI](https://github.com/Comfy-Org/ComfyUI) 和 `comfy-cli`，将 CLI 指向提供此版本的 Registry。

```bash
comfy node install comfyui-haigc-toolkit-offline@1.0.6 --mode local --no-deps --exit-on-fail
```

`--no-deps` 会跳过依赖安装，运行时使用镜像和包中已有的依赖。重启 ComfyUI 后，双击画布搜索 `视频拼接 🎞️`。

参考环境为 Linux x86_64、Python 3.12 和 ComfyUI 0.48.1。

---

[打包说明](PACKAGING.md) · [许可协议](LICENSE)

<a name="original"></a>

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
