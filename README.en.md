# HAIGC Toolkit

[简体中文](README.md) · English

## About

Trim, concatenate and loop video clips, inspect frame data and extract audio tracks for further editing.

**Features**

- Concatenate up to ten clips
- Set common dimensions, frame rate and resize mode
- Return frames, audio and video metadata separately

<a name="catalog"></a>

[Browse all 37 nodes and wiring diagrams](docs-en/nodes.md)

## Examples

<details>
<summary>Join video clips and extract audio</summary>

1. Connect two video clips.
2. Match dimensions and frame rates.
3. Join clips in input order.
4. Extract frames and audio.

Nodes · [视频加载器 📂](docs-en/ports-03.md#node-22) · [视频拼接 🎞️](docs-en/ports-03.md#node-26)

![Join video clips and extract audio (Chinese diagram)](docs-cn/art/workflow.svg)

![视频加载器 📂 wiring diagram](docs-cn/art/node-022.svg)

</details>

<details>
<summary>Ordered batch duplication</summary>

The workflow repeats a batch of `2` images `3` times in order and reads the total count.

Example node · [图像批次复制 🔄](docs-en/ports-01.md#node-1)

![Ordered batch duplication](docs-cn/art/node-001.svg)

</details>

## ComfyUI workflow

[Ordered batch duplication · API JSON](https://github.com/allenflux/comfyui-workflow-checks/blob/main/workflows/040-duplicate-batch.json)

The preview should contain `6`.

<a name="install"></a>

## Installation

Install [ComfyUI](https://github.com/Comfy-Org/ComfyUI) and `comfy-cli`, then configure the CLI to use the registry that hosts this version.

```bash
comfy node install comfyui-haigc-toolkit-offline@1.0.6 --mode local --no-deps --exit-on-fail
```

`--no-deps` skips dependency installation. The package uses the libraries in the image and the bundle. Restart ComfyUI, double-click the canvas and search for `视频拼接 🎞️`.

Reference environment · Linux x86_64 · Python 3.12 · ComfyUI 0.48.1

---

[Packaging](PACKAGING.md) · [License](LICENSE) · [Original documentation](README.md#original)
