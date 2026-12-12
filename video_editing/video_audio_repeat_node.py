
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
import math
import torch


class VideoAudioRepeatNode:
    @classmethod
    def INPUT_TYPES(cls):
        return {
            "required": {
                "images": ("IMAGE",),
                "音频": ("AUDIO",),
                "视频帧率": ("FLOAT", {
                    "default": 30.0,
                    "min": 1.0,
                    "max": 120.0,
                    "step": 0.1
                }),
                "音频处理方式": (["替换原视频音频", "音频拼接到后面"], {
                    "default": "替换原视频音频"
                }),
            },
            "optional": {
                "原视频音频": ("AUDIO",),
            }
        }

    RETURN_TYPES = ("IMAGE", "AUDIO", "INT", "FLOAT")
    RETURN_NAMES = ("视频", "音频", "输出帧数", "输出时长")
    FUNCTION = "match_audio"
    CATEGORY = "HAIGC工具集/视频剪辑"

    def match_audio(self, images, 音频, 视频帧率, 音频处理方式, 原视频音频=None):
        batch_size = images.shape[0]
        if batch_size <= 0:
            return (images, self._empty_audio(), 0, 0.0)

        input_audio = self._normalize_audio(音频)
        original_audio = self._normalize_audio(原视频音频) if 原视频音频 is not None else self._empty_audio()

        input_duration = self._audio_duration(input_audio)
        original_duration = self._audio_duration(original_audio)

        if 音频处理方式 == "音频拼接到后面" and original_duration > 0:
            target_duration = original_duration + input_duration
        else:
            target_duration = input_duration

        if target_duration <= 0:
            output_frames = batch_size
            output_duration = output_frames / 视频帧率
            return (images, self._select_audio(音频处理方式, input_audio, original_audio), output_frames, output_duration)

        target_frames = max(1, int(round(target_duration * 视频帧率)))

        if target_frames <= batch_size:
            result = images[:target_frames]
        else:
            repeat_count = int(math.ceil(target_frames / batch_size))
            result = images.repeat(repeat_count, 1, 1, 1)[:target_frames]

        output_audio = self._select_audio(音频处理方式, input_audio, original_audio)
        output_frames = result.shape[0]
        output_duration = output_frames / 视频帧率

        print(f"[音频匹配视频] {batch_size}帧 → {output_frames}帧, 目标时长 {target_duration:.3f}s")

        return (result, output_audio, output_frames, output_duration)

    def _select_audio(self, mode, input_audio, original_audio):
        if mode == "音频拼接到后面":
            return self._concat_audio(original_audio, input_audio)
        return input_audio if self._audio_duration(input_audio) > 0 else original_audio

    def _concat_audio(self, first_audio, second_audio):
        if self._audio_duration(first_audio) <= 0:
            return second_audio
        if self._audio_duration(second_audio) <= 0:
            return first_audio

        sr1 = int(first_audio.get("sample_rate", 44100) or 44100)
        sr2 = int(second_audio.get("sample_rate", 44100) or 44100)
        if sr1 != sr2:
            print(f"[音频匹配视频] 采样率不一致: {sr1} vs {sr2}, 已使用输入音频")
            return second_audio

        wav1 = first_audio.get("waveform")
        wav2 = second_audio.get("waveform")
        if not isinstance(wav1, torch.Tensor) or not isinstance(wav2, torch.Tensor):
            return second_audio

        return {
            "waveform": _om.guarded_cat([wav1, wav2], dim=2),
            "sample_rate": sr1
        }

    def _normalize_audio(self, audio):
        if not isinstance(audio, dict) or "waveform" not in audio:
            return self._empty_audio()

        waveform = audio.get("waveform")
        if not isinstance(waveform, torch.Tensor) or waveform.numel() == 0:
            return {"waveform": _om.guarded_zeros((1, 2, 0)), "sample_rate": int(audio.get("sample_rate", 44100) or 44100)}

        if waveform.dim() == 2:
            waveform = waveform.unsqueeze(0)
        elif waveform.dim() == 1:
            waveform = waveform.view(1, 1, -1)

        if waveform.shape[1] == 1:
            waveform = waveform.repeat(1, 2, 1)

        return {
            "waveform": waveform,
            "sample_rate": int(audio.get("sample_rate", 44100) or 44100)
        }

    def _audio_duration(self, audio):
        if not isinstance(audio, dict) or "waveform" not in audio:
            return 0.0
        waveform = audio.get("waveform")
        if not isinstance(waveform, torch.Tensor) or waveform.numel() == 0:
            return 0.0
        sample_rate = int(audio.get("sample_rate", 44100) or 44100)
        if sample_rate <= 0:
            return 0.0
        return waveform.shape[-1] / sample_rate

    def _empty_audio(self):
        return {"waveform": _om.guarded_zeros((1, 2, 0)), "sample_rate": 44100}
