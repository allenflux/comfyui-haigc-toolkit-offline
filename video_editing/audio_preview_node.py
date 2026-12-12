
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
import os
import torch
import folder_paths
import random
import time
import numpy as np
import wave
try:
    import torchaudio
except ImportError:
    torchaudio = None
try:
    import scipy.io.wavfile as scipy_wav
except ImportError:
    scipy_wav = None

class AudioPreviewNode:
    """音频剪辑节点（支持多音频输入）"""
    
    @classmethod
    def INPUT_TYPES(cls):
        return {
            "required": {
                "audio_1": ("AUDIO",),
                "剪辑模式": (["保留选中区域", "删除选中区域", "保留起始时间及之后", "保留起始时间及之前"],),
            },
            "optional": {
                "audio_2": ("AUDIO",),
                "串联输入": ("AUDIO",),
                "起始时间": ("FLOAT", {
                    "default": 0,
                    "min": 0,
                    "max": 100000,
                    "step": 0.1,
                    "forceInput": True,
                    "display": "number",
                    "tooltip": "输出音频的起始时间（秒）"
                }),
                "结束时间": ("FLOAT", {
                    "default": 0,
                    "min": 0,
                    "max": 100000,
                    "step": 0.1,
                    "forceInput": True,
                    "display": "number",
                    "tooltip": "输出音频的结束时间（秒），0表示直到结束"
                }),
            }
        }
    
    RETURN_TYPES = ("AUDIO", "AUDIO")
    RETURN_NAMES = ("音频", "仅当前裁剪音频")
    OUTPUT_NODE = False
    FUNCTION = "process_audio"
    CATEGORY = "HAIGC工具集/视频剪辑"
    
    def process_audio(self, audio_1, 剪辑模式, audio_2=None, 串联输入=None, 起始时间=0, 结束时间=0):
        """处理音频剪辑"""
        
        # Collect all inputs
        inputs = [audio_1]
        if audio_2 is not None: inputs.append(audio_2)
        
        # Process each audio
        processed_audios = []
        
        # Find max duration to align sample rates or just assume compatibility
        # For simplicity, we process each independently then maybe mix?
        # User said "Add 3 input ports". Usually implies mixing or concatenation.
        # But if it's "Clip", maybe they want to clip ALL of them to the same range?
        # I will assume mixing (overlay) for now as it's a "Toolkit". 
        # Actually, let's just concatenate them in time? No, that's "Concat".
        # Let's assume mixing (summing) them.
        
        # First, unify sample rates if needed (skip for now, assume same)
        # We will clip each one and then return the first one? No.
        # If multiple inputs, likely mix.
        
        # Actually, let's look at ComfyUI standards. Usually "Audio Batch" is a thing.
        # But here, let's just process the FIRST one primarily, or mix all.
        # Given "Video Editing", mixing background music + voice is common.
        
        # Let's mix them.
        target_sample_rate = 44100
        mixed_waveform = None
        mixed_count = 0
        
        for audio in inputs:
            if audio is None: continue
            
            waveform = audio.get("waveform")
            sample_rate = audio.get("sample_rate", 44100)
            
            if not isinstance(waveform, torch.Tensor): continue
            
            # Resample if needed (simplistic)
            if sample_rate != target_sample_rate and torchaudio is not None:
                resampler = torchaudio.transforms.Resample(sample_rate, target_sample_rate)
                waveform = resampler(waveform)
                sample_rate = target_sample_rate
                
            # Handle dimensions (B, C, N)
            if waveform.dim() == 2: waveform = waveform.unsqueeze(0)
            
            # Initialize mixed_waveform
            if mixed_waveform is None:
                mixed_waveform = waveform
            else:
                # Pad to match length
                max_len = max(mixed_waveform.shape[-1], waveform.shape[-1])
                
                # Pad mixed
                if mixed_waveform.shape[-1] < max_len:
                    padding = _om.guarded_zeros((mixed_waveform.shape[0], mixed_waveform.shape[1], max_len - mixed_waveform.shape[-1]), device=mixed_waveform.device)
                    mixed_waveform = _om.guarded_cat([mixed_waveform, padding], dim=-1)
                    
                # Pad current
                if waveform.shape[-1] < max_len:
                    padding = _om.guarded_zeros((waveform.shape[0], waveform.shape[1], max_len - waveform.shape[-1]), device=waveform.device)
                    waveform = _om.guarded_cat([waveform, padding], dim=-1)
                
                # Add (Mix)
                mixed_waveform = mixed_waveform + waveform
            mixed_count += 1
                
        if mixed_waveform is None:
             return (None,)
             
        if mixed_count > 1:
            mixed_waveform = torch.clamp(mixed_waveform, -1.0, 1.0)
            
        # Now Clip
        total_samples = mixed_waveform.shape[-1]
        
        start_sec = max(0, float(起始时间))
        end_sec = max(0, float(结束时间))
        
        start_sample = int(start_sec * target_sample_rate)
        end_sample = int(end_sec * target_sample_rate) if end_sec > 0 else total_samples
        
        start_sample = min(start_sample, total_samples)
        end_sample = min(end_sample, total_samples)
        
        ranges = []
        if 剪辑模式 == "保留选中区域":
            if end_sec == 0: ranges.append((start_sample, total_samples))
            else:
                if start_sample > end_sample: ranges.append((end_sample, start_sample))
                else: ranges.append((start_sample, end_sample))
        elif 剪辑模式 == "删除选中区域":
            s, e = start_sample, end_sample
            if end_sec == 0: ranges.append((0, s))
            else:
                if s > e: s, e = e, s
                if s > 0: ranges.append((0, s))
                if e < total_samples: ranges.append((e, total_samples))
        elif 剪辑模式 == "保留起始时间及之后":
            ranges.append((start_sample, total_samples))
        elif 剪辑模式 == "保留起始时间及之前":
            ranges.append((0, start_sample))
            
        final_parts = []
        for s, e in ranges:
            if e > s:
                final_parts.append(mixed_waveform[:, :, s:e])
                
        if final_parts:
            final_waveform = _om.guarded_cat(final_parts, dim=-1)
        else:
            final_waveform = _om.guarded_zeros((mixed_waveform.shape[0], mixed_waveform.shape[1], 0))

        clipped_audio = {"waveform": final_waveform, "sample_rate": target_sample_rate}

        if 串联输入 is not None and isinstance(串联输入, dict):
            chain_waveform = 串联输入.get("waveform")
            chain_sample_rate = 串联输入.get("sample_rate", target_sample_rate)
            if isinstance(chain_waveform, torch.Tensor):
                if chain_waveform.dim() == 2:
                    chain_waveform = chain_waveform.unsqueeze(0)
                if chain_sample_rate != target_sample_rate and torchaudio is not None:
                    resampler = torchaudio.transforms.Resample(chain_sample_rate, target_sample_rate)
                    chain_waveform = resampler(chain_waveform)
                if chain_waveform.shape[1] != final_waveform.shape[1]:
                    if chain_waveform.shape[1] == 1:
                        chain_waveform = chain_waveform.repeat(1, final_waveform.shape[1], 1)
                    elif final_waveform.shape[1] == 1:
                        final_waveform = final_waveform.repeat(1, chain_waveform.shape[1], 1)
                    else:
                        target_channels = min(chain_waveform.shape[1], final_waveform.shape[1])
                        chain_waveform = chain_waveform[:, :target_channels, :]
                        final_waveform = final_waveform[:, :target_channels, :]
                final_waveform = _om.guarded_cat([chain_waveform, final_waveform], dim=-1)
            
        return ({"waveform": final_waveform, "sample_rate": target_sample_rate}, clipped_audio)

def _audio_state_path():
    return os.path.join(os.path.dirname(__file__), "_haigc_last_audio.json")

def _load_last_audio():
    path = _audio_state_path()
    if not os.path.isfile(path):
        return ""
    try:
        with open(path, "r", encoding="utf-8") as f:
            data = f.read().strip()
        return data if data else ""
    except Exception:
        return ""

def _save_last_audio(filename):
    try:
        with open(_audio_state_path(), "w", encoding="utf-8") as f:
            f.write(filename or "")
    except Exception:
        pass

def _list_audio_files():
    input_dir = folder_paths.get_input_directory()
    if not os.path.exists(input_dir):
        return [""]
    exts = ('.wav', '.mp3', '.ogg', '.flac', '.m4a')
    files = sorted([f for f in os.listdir(input_dir) if f.lower().endswith(exts)])
    return files if files else [""]

class HAIGC_LoadAudioStart:
    """加载音频（设置起始时间）"""
    @classmethod
    def INPUT_TYPES(cls):
        files = _list_audio_files()
        last_audio = _load_last_audio()
        audio_options = {"default": last_audio} if last_audio in files else {}
        return {
            "required": {
                "audio_file": (files, audio_options),
                "起始时间": ("FLOAT", {"default": 0, "min": 0, "max": 100000, "step": 0.1, "display": "number"}),
            }
        }
    
    RETURN_TYPES = ("AUDIO", "FLOAT")
    RETURN_NAMES = ("音频", "起始时间")
    FUNCTION = "load_audio_start"
    CATEGORY = "HAIGC工具集/视频剪辑"

    def load_audio_start(self, audio_file, 起始时间):
        _save_last_audio(audio_file)
        audio_path = folder_paths.get_annotated_filepath(audio_file)
        
        if torchaudio is None:
             raise ImportError("torchaudio is required for audio loading")
             
        waveform, sample_rate = torchaudio.load(audio_path)
        
        if waveform.dim() == 2: # (C, N)
            waveform = waveform.unsqueeze(0) # (1, C, N)
            
        return ({"waveform": waveform, "sample_rate": sample_rate}, 起始时间)

class HAIGC_LoadAudioEnd:
    """加载音频（设置结束时间）"""
    @classmethod
    def INPUT_TYPES(cls):
        files = _list_audio_files()
        last_audio = _load_last_audio()
        audio_options = {"default": last_audio} if last_audio in files else {}
        return {
            "required": {
                "audio_file": (files, audio_options),
                "结束时间": ("FLOAT", {"default": 0, "min": 0, "max": 100000, "step": 0.1, "display": "number"}),
            }
        }
    
    RETURN_TYPES = ("AUDIO", "FLOAT")
    RETURN_NAMES = ("音频", "结束时间")
    FUNCTION = "load_audio_end"
    CATEGORY = "HAIGC工具集/视频剪辑"

    def load_audio_end(self, audio_file, 结束时间):
        _save_last_audio(audio_file)
        audio_path = folder_paths.get_annotated_filepath(audio_file)
        
        if torchaudio is None:
             raise ImportError("torchaudio is required for audio loading")
             
        waveform, sample_rate = torchaudio.load(audio_path)
        
        if waveform.dim() == 2: # (C, N)
            waveform = waveform.unsqueeze(0) # (1, C, N)
            
        return ({"waveform": waveform, "sample_rate": sample_rate}, 结束时间)

