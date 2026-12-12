
# [comfyui-offline] 运行前内存预检与离线安全辅助加载
def _load_offline_mem_helper():
    import importlib.util as _iu, os as _os, sys as _sys
    _k = '_comfy_offline_mem_39f8cf0f21'
    _m = _sys.modules.get(_k)
    if _m is None:
        _p = _os.path.normpath(_os.path.join(_os.path.dirname(_os.path.abspath(__file__)), '..', '_offline_memory.py'))
        _sp = _iu.spec_from_file_location(_k, _p)
        _m = _iu.module_from_spec(_sp)
        _sys.modules[_k] = _m
        _sp.loader.exec_module(_m)
    return _m
_om = _load_offline_mem_helper()
import torch
import torch.nn.functional as F


class VideoImageInsertNode:
    @classmethod
    def INPUT_TYPES(cls):
        return {
            "required": {
                "视频": ("IMAGE",),
                "插入图片": ("IMAGE",),
                "视频帧率": ("FLOAT", {
                    "default": 30.0,
                    "min": 1.0,
                    "max": 120.0,
                    "step": 0.1
                }),
                "插入时间": ("FLOAT", {
                    "default": 0.0,
                    "min": 0.0,
                    "max": 3600.0,
                    "step": 0.01
                }),
                "插入时长": ("FLOAT", {
                    "default": 1.0,
                    "min": 0.01,
                    "max": 3600.0,
                    "step": 0.01
                }),
            }
        }

    RETURN_TYPES = ("IMAGE", "INT", "FLOAT")
    RETURN_NAMES = ("视频", "输出帧数", "输出时长")
    FUNCTION = "insert_image"
    CATEGORY = "HAIGC工具集/视频剪辑"

    def insert_image(self, 视频, 插入图片, 视频帧率, 插入时间, 插入时长):
        batch, height, width, channels = 视频.shape
        if batch <= 0:
            return (视频, 0, 0.0)

        image_frame = self._prepare_image_frame(插入图片, width, height, 视频.device, 视频.dtype)
        start_idx = max(0, int(round(插入时间 * 视频帧率)))
        duration_frames = max(1, int(round(插入时长 * 视频帧率)))

        if start_idx > batch:
            start_idx = batch

        insert_frames = image_frame.repeat(duration_frames, 1, 1, 1)

        before = 视频[:start_idx]
        after = 视频[start_idx:]
        result = _om.guarded_cat([before, insert_frames, after], dim=0)

        output_frames = result.shape[0]
        output_duration = output_frames / 视频帧率

        print(f"[图片插入] 插入时间 {插入时间:.2f}s, 时长 {插入时长:.2f}s, 输出 {output_frames}帧")

        return (result, output_frames, output_duration)

    def _prepare_image_frame(self, image, target_w, target_h, device, dtype):
        if not isinstance(image, torch.Tensor):
            return _om.guarded_zeros((1, target_h, target_w, 3), device=device, dtype=dtype)

        if image.dim() == 3:
            image = image.unsqueeze(0)

        image = image[:1].to(device=device, dtype=dtype)

        if image.shape[1] == target_h and image.shape[2] == target_w:
            return image

        image_nchw = image.permute(0, 3, 1, 2)
        resized = _om.guarded_interpolate(image_nchw, size=(target_h, target_w), mode="bilinear", align_corners=False)
        return resized.permute(0, 2, 3, 1)
