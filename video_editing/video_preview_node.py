"""
视频预览节点
用于显示视频加载器的详细预览信息，包括当前帧数显示
支持裁剪和输出指定范围的视频帧
"""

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
try:
    import cv2
except ImportError:
    cv2 = None

from .video_loader_node import VideoLoaderNode

class VideoPreviewNode:
    """视频预览节点"""
    
    @classmethod
    def INPUT_TYPES(cls):
        return {
            "required": {
                "起始帧": ("INT", {
                    "default": 0,
                    "min": 0,
                    "max": 100000,
                    "step": 1,
                    "display": "number",
                    "tooltip": "输出视频的起始帧"
                }),
                "结束帧": ("INT", {
                    "default": 0,
                    "min": 0,
                    "max": 100000,
                    "step": 1,
                    "display": "number",
                    "tooltip": "输出视频的结束帧，0表示直到视频结束"
                }),
                "剪辑模式": (["保留选中区域", "删除选中区域", "保留起始帧及之后", "保留起始帧及之前", "单帧"],),
                "seed": ("INT", {"default": 0, "min": 0, "max": 0xffffffffffffffff}),
            },
            "optional": {
                "视频": ("IMAGE",),
                "音频": ("AUDIO",),
                "视频信息": ("HAIGC_VIDEOINFO",),
            }
        }
    
    RETURN_TYPES = ("IMAGE", "AUDIO", "HAIGC_VIDEOINFO", "INT", "INT")
    RETURN_NAMES = ("视频", "音频", "视频信息", "起始帧", "结束帧")
    OUTPUT_NODE = True
    FUNCTION = "preview_and_process_video"
    CATEGORY = "HAIGC工具集/视频剪辑"
    
    def preview_and_process_video(self, 起始帧, 结束帧, seed=0, 剪辑模式="保留选中区域", 视频=None, 音频=None, 视频信息=None):
        """预览并处理视频"""
        
        # 兼容处理
        video_info = 视频信息
        video = 视频
        audio = 音频
        
        # 确保 video_info 存在
        if video_info is None:
             video_info = {}
             
        # 获取视频路径
        source_path = video_info.get("source_path", "")
        
        # 如果路径不存在且没有传入视频tensor，返回空数据但保留UI以显示错误（如果有的话）
        if (not source_path or not os.path.exists(source_path)) and video is None:
            empty_img = _om.guarded_zeros((1, 64, 64, 3))
            empty_audio = {"waveform": _om.guarded_zeros((1, 2, 0)), "sample_rate": 44100}
            return {"ui": {"videos": []}, "result": (empty_img, empty_audio, video_info)}
            
        loader = VideoLoaderNode()
        
        # 1. 构建预览信息（直接使用传入的video_info中的参数，避免重新读取文件）
        width = video_info.get("width", 0)
        height = video_info.get("height", 0)
        fps = video_info.get("fps", 0)
        total_frames = video_info.get("total_frames", video_info.get("frame_count", 0))
        duration = video_info.get("duration", 0)
        base_offset = int(video_info.get("chain_frame_offset", video_info.get("frame_offset", 0)) or 0)
        stream_frames = int(video_info.get("frame_count", 0) or 0)
        if total_frames and total_frames > 0:
            max_available = max(int(total_frames) - base_offset, 0)
            if stream_frames <= 0 or stream_frames > max_available:
                stream_frames = max_available
        
        # 如果有输入视频tensor，使用它的帧数覆盖 stream_frames
        if video is not None:
            stream_frames = video.shape[0]
            
            # 如果存在cv2，尝试将中间结果保存为临时文件以便预览
            if cv2 is not None:
                try:
                    temp_dir = folder_paths.get_temp_directory()
                    filename = f"clip_preview_{int(time.time())}_{random.randint(0, 10000)}.mp4"
                    filepath = os.path.join(temp_dir, filename)
                    
                    # 转换 tensor (B, H, W, C) -> numpy (B, H, W, C)
                    # 确保在 CPU
                    video_np = (video.cpu().numpy() * 255).astype(np.uint8)
                    
                    h, w = video_np.shape[1:3]
                    # cv2 requires BGR
                    # codec
                    # Try avc1 (H.264) first as it's most compatible with browsers
                    try:
                        fourcc = cv2.VideoWriter_fourcc(*'avc1')
                    except:
                        fourcc = cv2.VideoWriter_fourcc(*'mp4v')
                        
                    # Use fps from video_info or default 30
                    save_fps = fps if fps > 0 else 30.0
                    
                    out = cv2.VideoWriter(filepath, fourcc, save_fps, (w, h))
                    
                    # If avc1 failed to initialize, fallback to mp4v
                    if not out.isOpened():
                        print("[VideoPreview] avc1 codec failed, falling back to mp4v")
                        fourcc = cv2.VideoWriter_fourcc(*'mp4v')
                        out = cv2.VideoWriter(filepath, fourcc, save_fps, (w, h))
                    
                    if out.isOpened():
                        for frame in video_np:
                            out.write(cv2.cvtColor(frame, cv2.COLOR_RGB2BGR))
                        out.release()
                        
                        # 更新 source_path 和相关信息，以便预览窗口显示正确的中间视频
                        source_path = filepath
                        total_frames = stream_frames
                        width = w
                        height = h
                        has_audio = False # Temp preview has no audio
                        if fps > 0:
                            duration = total_frames / fps
                    else:
                        print(f"[VideoPreview] Failed to open VideoWriter for {filepath}")
                        
                except Exception as e:
                    print(f"[VideoPreview] 保存中间预览视频失败: {e}")
        
        # 尝试获取文件大小和比特率，用于预览显示
        try:
            if source_path and os.path.exists(source_path):
                file_size_mb = os.path.getsize(source_path) / (1024 * 1024)
            else:
                file_size_mb = 0
        except:
            file_size_mb = video_info.get("file_size_mb", 0)
            
        video_bitrate_kbps = video_info.get("video_bitrate_kbps", 0)
        audio_bitrate_kbps = video_info.get("audio_bitrate_kbps", 0)
        has_audio = video_info.get("has_audio", False)
        
        # 重新构建预览UI信息
        ui_info = loader._build_video_preview(
            video_path=source_path,
            fps=fps,
            frame_count=total_frames,
            duration=duration,
            has_audio=has_audio,
            file_size_mb=round(file_size_mb, 2),
            width=width,
            height=height,
            video_bitrate_kbps=video_bitrate_kbps,
            audio_bitrate_kbps=audio_bitrate_kbps
        )
        
        # 确保将 video_info 中的所有键值对更新到 ui_info 的 videos[0] 中
        if ui_info and "videos" in ui_info and len(ui_info["videos"]) > 0:
            ui_info["videos"][0].update({
                "video_bitrate_kbps": video_bitrate_kbps,
                "audio_bitrate_kbps": audio_bitrate_kbps
            })

        # 2. 根据剪辑模式确定要加载的片段范围
        ranges_to_load = []
        
        start_f = int(起始帧 or 0)
        end_f = int(结束帧 or 0)
        if stream_frames > 0:
            start_f = min(max(start_f, 0), max(stream_frames - 1, 0))
            if end_f > 0:
                end_f = min(max(end_f, 0), stream_frames)
        
        if 剪辑模式 == "保留选中区域":
            # 标准模式：保留 start 到 end
            # 如果 end 为 0，表示直到结束
            if end_f == 0:
                ranges_to_load.append((start_f, stream_frames if stream_frames > 0 else 0))
            else:
                # 如果 start > end，自动交换 (用户体验优化)
                if start_f > end_f:
                    ranges_to_load.append((end_f, start_f))
                else:
                    ranges_to_load.append((start_f, end_f))
        
        elif 剪辑模式 == "单帧":
            # 单帧模式：只保留指定的单帧
            # 1. 总是保留 Start 帧
            ranges_to_load.append((start_f, start_f + 1))
            
            # 2. 如果 End > 0，也保留 End 帧
            if end_f > 0 and end_f != start_f:
                ranges_to_load.append((end_f, end_f + 1))
                    
        elif 剪辑模式 == "删除选中区域":
            # 删除模式：保留 [0, start) 和 (end, total]
            # 首先规范化 start 和 end
            s = start_f
            e = end_f
            
            # 处理 end=0 的情况 (表示到末尾)
            # 如果删除 "Start 到 End(末尾)"，则只保留 "0 到 Start"
            if e == 0:
                ranges_to_load.append((0, s))
            else:
                # 如果 start > end，交换它们以确定要删除的中间部分
                if s > e:
                    s, e = e, s
                
                # 添加第一段：0 到 s
                if s > 0:
                    ranges_to_load.append((0, s))
                
                # 添加第二段：e 到 结束
                # 注意：如果 e >= total_frames，则不需要添加
                if e < (stream_frames if stream_frames > 0 else total_frames):
                    ranges_to_load.append((e, stream_frames if stream_frames > 0 else 0))
                    
        elif 剪辑模式 == "保留起始帧及之后":
            # 忽略结束帧参数
            ranges_to_load.append((start_f, stream_frames if stream_frames > 0 else 0))
            
        elif 剪辑模式 == "保留起始帧及之前":
            # 忽略结束帧参数，保留 0 到 start
            ranges_to_load.append((0, start_f))
            
        # 3. 加载并合并所有片段
        final_images = []
        final_audio_waveforms = []
        final_sample_rate = 44100
        
        # 3.1 如果传入了 video tensor，直接进行切片处理
        if video is not None:
            # 修正范围中的 0 为实际帧数
            actual_stream_frames = video.shape[0]
            processed_ranges = []
            for (s, e) in ranges_to_load:
                if e == 0 or e > actual_stream_frames:
                    e = actual_stream_frames
                processed_ranges.append((s, e))
            
            for (s, e) in processed_ranges:
                if s < actual_stream_frames:
                    # 图像切片
                    sliced_video = video[s:e]
                    if sliced_video.shape[0] > 0:
                        final_images.append(sliced_video)
                    
                    # 音频切片 (如果存在音频)
                    if audio is not None and "waveform" in audio:
                        wav = audio["waveform"]
                        sample_rate = audio.get("sample_rate", 44100)
                        final_sample_rate = sample_rate
                        
                        # 计算音频对应的采样点范围
                        # audio shape: (batch, channels, samples) usually (1, 2, N)
                        if wav.dim() == 3:
                            total_samples = wav.shape[2]
                        else:
                            total_samples = wav.shape[1] # if 2D
                            
                        # 计算每帧的采样点数
                        # samples_per_frame = sample_rate / fps
                        if fps > 0:
                            start_sample = int(s / fps * sample_rate)
                            end_sample = int(e / fps * sample_rate)
                            
                            start_sample = min(start_sample, total_samples)
                            end_sample = min(end_sample, total_samples)
                            
                            if end_sample > start_sample:
                                if wav.dim() == 3:
                                    sliced_audio = wav[:, :, start_sample:end_sample]
                                else:
                                    sliced_audio = wav[:, start_sample:end_sample]
                                    
                                if sliced_audio.numel() > 0:
                                    # 统一转为 3D tensor
                                    if sliced_audio.dim() == 2:
                                        sliced_audio = sliced_audio.unsqueeze(0)
                                    final_audio_waveforms.append(sliced_audio)

        # 3.2 如果没有传入 video tensor，则从磁盘加载
        else:
            # 转换相对范围为绝对范围 (针对磁盘加载)
            ranges_to_load_abs = [
                (base_offset + s, 0 if e == 0 else base_offset + e)
                for (s, e) in ranges_to_load
            ]

            for (s, e) in ranges_to_load_abs:
                # 调用 VideoLoaderNode 的 load_video 方法
                load_result = loader.load_video(
                    视频文件="", 
                    起始帧=s,
                    结束帧=e,
                    帧率=0, 
                    跳帧=1, 
                    视频路径=source_path,
                    目标宽度=0,
                    目标高度=0
                )
                
                res_images, res_audio, res_info = load_result["result"]
                
                # 检查是否是错误占位符 (通过 info 中的 error 判断)
                if res_info and "error" in res_info:
                    print(f"[VideoPreview] 加载片段 {s}-{e} 失败: {res_info['error']}")
                    continue
                    
                if res_images is not None and res_images.shape[0] > 0:
                    final_images.append(res_images)
                
                if res_audio and "waveform" in res_audio:
                    wav = res_audio["waveform"]
                    # 确保是 tensor
                    if not isinstance(wav, torch.Tensor):
                         wav = torch.tensor(wav)
                    
                    if wav.numel() > 0:
                        final_audio_waveforms.append(wav)
                        final_sample_rate = res_audio.get("sample_rate", 44100)
        
        # 计算输出的 frame_offset，用于下一个节点的预览
        # 如果是 tensor 处理，base_offset 保持不变，加上第一个片段的相对起始
        # 如果是磁盘加载，base_offset 也是保持不变，加上第一个片段的相对起始
        # 因为 output_frame_offset 总是表示相对于原始视频的偏移
        output_frame_offset = base_offset
        if ranges_to_load:
            output_frame_offset = base_offset + ranges_to_load[0][0]

        # 合并结果
        if not final_images:
            # 如果没有加载到任何图像，返回空
            empty_img = _om.guarded_zeros((1, 64, 64, 3))
            empty_audio = {"waveform": _om.guarded_zeros((1, 2, 0)), "sample_rate": 44100}
            # 更新 info 为 0 帧
            out_info = video_info.copy()
            out_info["frame_count"] = 0
            out_info["duration"] = 0
            if ui_info and "videos" in ui_info and len(ui_info["videos"]) > 0:
                ui_info["videos"][0].update({
                    "start_frame": int(output_frame_offset),
                    "end_frame": int(output_frame_offset),
                    "frame_offset": int(output_frame_offset)
                })
            return {"ui": ui_info, "result": (empty_img, empty_audio, out_info, int(output_frame_offset), int(output_frame_offset))}
            
        # 拼接图像
        output_images = _om.guarded_cat(final_images, dim=0)
        
        # 拼接音频
        if final_audio_waveforms:
            # 音频 waveform 形状应该是 (batch, channels, samples) usually (1, 2, N)
            # 我们需要在最后一个维度拼接 (时间维度)
            # 检查维度
            valid_waveforms = []
            for w in final_audio_waveforms:
                if w.dim() == 3:
                    valid_waveforms.append(w)
                elif w.dim() == 2:
                    valid_waveforms.append(w.unsqueeze(0))
            
            if valid_waveforms:
                output_audio_waveform = _om.guarded_cat(valid_waveforms, dim=2)
                output_audio = {"waveform": output_audio_waveform, "sample_rate": final_sample_rate}
            else:
                output_audio = {"waveform": _om.guarded_zeros((1, 2, 0)), "sample_rate": 44100}
        else:
            output_audio = {"waveform": _om.guarded_zeros((1, 2, 0)), "sample_rate": 44100}
            
        # 更新视频信息
        output_info = video_info.copy()
        output_info["frame_count"] = output_images.shape[0]
        if fps > 0:
            output_info["duration"] = output_images.shape[0] / fps
        else:
            output_info["duration"] = 0
        output_info["frame_offset"] = int(output_frame_offset)
        if 剪辑模式 == "删除选中区域":
            output_info["chain_frame_offset"] = int(base_offset)
        else:
            output_info["chain_frame_offset"] = int(output_frame_offset + output_images.shape[0])
        if ui_info and "videos" in ui_info and len(ui_info["videos"]) > 0:
            # 更新预览信息以反映用户选择的参数，而不是输出视频的结构
            # 这样用户可以看到他们选择的“剪辑点”
            display_start = start_f
            display_end = end_f
            
            if 剪辑模式 == "单帧":
                # 单帧模式下，如果 End=0，意味着只选 Start 帧
                # 所以 End Preview 应该显示 Start 帧（或者让前端处理，但为了明确，我们这里设为 Start）
                if display_end == 0:
                    display_end = display_start
            
            ui_info["videos"][0].update({
                "start_frame": int(display_start),
                "end_frame": int(display_end),
                "frame_offset": int(output_frame_offset)
            })
            
        output_start_frame = int(output_frame_offset)
        output_end_frame = int(output_frame_offset + output_images.shape[0] - 1)
        if 剪辑模式 != "删除选中区域":
            output_info["chain_frame_offset"] = int(output_end_frame + 1)
        return {"ui": ui_info, "result": (output_images, output_audio, output_info, output_start_frame, output_end_frame)}
