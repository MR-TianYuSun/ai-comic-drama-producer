#!/usr/bin/env python3
"""
AI漫剧视频合成脚本
将视频片段、配音、BGM合成最终成片
"""

import argparse
import json
import sys
import subprocess
import os
from datetime import datetime

def check_ffmpeg():
    """检查FFmpeg是否安装"""
    try:
        result = subprocess.run(['ffmpeg', '-version'], 
                              capture_output=True, 
                              text=True)
        return result.returncode == 0
    except FileNotFoundError:
        return False

def generate_concat_list(clips, output_dir):
    """生成FFmpeg拼接列表"""
    list_file = os.path.join(output_dir, "concat_list.txt")
    
    with open(list_file, 'w', encoding='utf-8') as f:
        for clip in clips:
            # 确保路径是绝对路径或正确的相对路径
            f.write(f"file '{clip}'\n")
    
    return list_file

def generate_filter_complex(clips, audio_config):
    """生成FFmpeg滤镜参数"""
    # 计算时长
    total_duration = sum(clip.get("duration", 5) for clip in clips)
    
    filters = []
    
    # 调整所有视频尺寸一致
    for i, clip in enumerate(clips):
        filters.append(f"[{i}:v]scale=1080:1920:force_original_aspect_ratio=decrease,pad=1080:1920:(ow-iw)/2:(oh-ih)/2,setsar=1[v{i}]")
    
    # 合并音频
    audio_filters = []
    for i, clip in enumerate(clips):
        if clip.get("audio"):
            audio_filters.append(f"[{i}:a]")
    
    return filters, total_duration

def synthesize_videos(clips, audio_config, output_path, platform="douyin"):
    """合成视频"""
    if not check_ffmpeg():
        return {
            "status": "error",
            "message": "FFmpeg未安装，请先安装FFmpeg"
        }
    
    # 平台参数
    platform_params = {
        "douyin": {"width": 1080, "height": 1920, "fps": 30, "bitrate": "2M"},
        "kuaishou": {"width": 1080, "height": 1920, "fps": 30, "bitrate": "2M"},
        "bilibili": {"width": 1920, "height": 1080, "fps": 30, "bitrate": "4M"},
        "xiaohongshu": {"width": 1080, "height": 1920, "fps": 30, "bitrate": "2M"},
        "youtube": {"width": 1920, "height": 1080, "fps": 30, "bitrate": "8M"}
    }
    
    params = platform_params.get(platform, platform_params["douyin"])
    
    # 生成输出目录
    output_dir = os.path.dirname(output_path) or "."
    os.makedirs(output_dir, exist_ok=True)
    
    # 解析输入数据
    # 支持两种格式：1) 直接是clips数组 2) 包含results的对象
    if isinstance(clips, dict):
        if "results" in clips:
            clips = clips["results"]
        elif "clips" in clips:
            clips = clips["clips"]
        else:
            clips = []
    
    # 生成拼接列表
    clip_files = []
    for clip in clips:
        if isinstance(clip, dict):
            path = clip.get("video_path") or clip.get("path") or clip.get("file")
            if path:
                clip_files.append(path)
        elif isinstance(clip, str):
            clip_files.append(clip)
    
    if not clip_files:
        return {
            "status": "error",
            "message": "未找到视频片段"
        }
    
    # 如果只有一段视频，直接复制
    if len(clip_files) == 1:
        cmd = [
            "ffmpeg", "-y",
            "-i", clip_files[0],
            "-c:v", "libx264",
            "-preset", "fast",
            "-b:v", params["bitrate"],
            "-r", str(params["fps"]),
            "-s", f"{params['width']}x{params['height']}",
            output_path
        ]
    else:
        # 多段视频拼接
        concat_list = generate_concat_list(clip_files, output_dir)
        
        cmd = [
            "ffmpeg", "-y",
            "-f", "concat",
            "-safe", "0",
            "-i", concat_list,
            "-c:v", "libx264",
            "-preset", "fast",
            "-b:v", params["bitrate"],
            "-r", str(params["fps"]),
            "-s", f"{params['width']}x{params['height']}",
            output_path
        ]
    
    # 执行合成
    try:
        result = subprocess.run(cmd, capture_output=True, text=True, timeout=300)
        
        if result.returncode == 0:
            # 添加字幕（如果有）
            subtitle_file = audio_config.get("subtitle_file")
            if subtitle_file and os.path.exists(subtitle_file):
                add_subtitles(output_path, subtitle_file, output_path)
            
            return {
                "status": "success",
                "output_path": output_path,
                "platform": platform,
                "resolution": f"{params['width']}x{params['height']}",
                "fps": params["fps"]
            }
        else:
            return {
                "status": "error",
                "message": f"FFmpeg执行失败: {result.stderr}"
            }
    except subprocess.TimeoutExpired:
        return {
            "status": "error",
            "message": "视频合成超时"
        }
    except Exception as e:
        return {
            "status": "error",
            "message": f"合成出错: {str(e)}"
        }

def add_subtitles(video_path, subtitle_path, output_path):
    """添加字幕"""
    cmd = [
        "ffmpeg", "-y",
        "-i", video_path,
        "-vf", f"subtitles='{subtitle_path}'",
        "-c:a", "copy",
        output_path
    ]
    subprocess.run(cmd, capture_output=True)

def main():
    parser = argparse.ArgumentParser(description="AI漫剧视频合成脚本")
    parser.add_argument("--clips", type=str, required=True,
                        help="视频片段JSON文件路径或JSON字符串")
    parser.add_argument("--audio", type=str, default=None,
                        help="音频配置JSON文件路径")
    parser.add_argument("--subtitle", type=str, default=None,
                        help="字幕文件路径（SRT格式）")
    parser.add_argument("--output", type=str, default="output/comic_drama.mp4",
                        help="输出文件路径")
    parser.add_argument("--platform", type=str, default="douyin",
                        choices=["douyin", "kuaishou", "bilibili", "xiaohongshu", "youtube"],
                        help="目标平台")
    
    args = parser.parse_args()
    
    # 解析clips
    if args.clips.startswith("["):
        clips = json.loads(args.clips)
    else:
        with open(args.clips, 'r', encoding='utf-8') as f:
            clips = json.load(f)
    
    # 解析audio
    audio_config = {}
    if args.audio:
        if os.path.exists(args.audio):
            with open(args.audio, 'r', encoding='utf-8') as f:
                audio_config = json.load(f)
    
    if args.subtitle:
        audio_config["subtitle_file"] = args.subtitle
    
    # 合成视频
    result = synthesize_videos(clips, audio_config, args.output, args.platform)
    
    # 输出JSON到stdout
    print(json.dumps(result, ensure_ascii=False, indent=2))
    
    return 0 if result["status"] == "success" else 1

if __name__ == "__main__":
    sys.exit(main())
