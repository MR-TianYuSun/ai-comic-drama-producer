#!/usr/bin/env python3
"""
AI漫剧即梦AI提示词生成脚本 v3.0
分镜JSON → 即梦AI可执行提示词（统一Schema v1.0）
"""

import argparse
import json
import sys
from datetime import datetime

SCHEMA_VERSION = "1.0"

# 画幅定义
ASPECT_RATIOS = {
    "douyin": {"name": "抖音/快手竖屏", "ratio": "9:16", "resolution": "1080x1920"},
    "bilibili": {"name": "B站横屏", "ratio": "16:9", "resolution": "1920x1080"},
    "xiaohongshu": {"name": "小红书竖屏", "ratio": "9:16", "resolution": "1080x1920"},
    "youtube": {"name": "YouTube横屏", "ratio": "16:9", "resolution": "1920x1080"},
    "9_16": {"name": "竖屏通用", "ratio": "9:16", "resolution": "1080x1920"},
    "16_9": {"name": "横屏通用", "ratio": "16:9", "resolution": "1920x1080"},
    "1_1": {"name": "方形", "ratio": "1:1", "resolution": "1080x1080"}
}

# 运镜关键词
CAMERA_KEYWORDS = {
    "固定": "固定镜头", "推镜头": "推镜头, push in", "拉镜头": "拉镜头, pull out",
    "摇镜头": "摇镜头, pan", "移镜头": "移镜头, dolly", "跟镜头": "跟镜头, follow",
    "升镜头": "升镜头, crane up", "降镜头": "降镜头, crane down",
    "环绕": "环绕镜头, orbit", "手持晃动": "手持晃动, handheld"
}

DEFAULT_NEGATIVE = "模糊, 变形, 扭曲, 多手, 多脚, 低分辨率, 水印, 文字, 噪点, 塑料质感"

def generate_prompts(storyboard_json, aspect_ratio=None):
    """从分镜生成即梦AI提示词"""
    episodes = storyboard_json.get("episodes", [])
    style = storyboard_json.get("style", "国漫写实")
    
    # 获取画幅信息
    storyboard_aspect = storyboard_json.get("aspect_ratio", {})
    if aspect_ratio and aspect_ratio not in ["", "auto"]:
        aspect_info = ASPECT_RATIOS.get(aspect_ratio, ASPECT_RATIOS["douyin"])
    elif storyboard_aspect:
        aspect_info = storyboard_aspect
    else:
        aspect_info = ASPECT_RATIOS["douyin"]
    
    all_episodes = []
    total_prompts = 0
    
    for episode in episodes:
        episode_prompts = generate_episode_prompts(episode, style, aspect_info)
        all_episodes.append(episode_prompts)
        total_prompts += episode_prompts["total_prompts"]
    
    return {
        "schema_version": SCHEMA_VERSION,
        "status": "success",
        "meta": {
            "generator": "AI Comic Drama Producer",
            "version": "3.0",
            "created_at": datetime.now().isoformat(),
            "schema_version": SCHEMA_VERSION,
            "source_storyboard": "storyboard.json"
        },
        "project_title": storyboard_json.get("project_title", ""),
        "style": style,
        "aspect": aspect_ratio or storyboard_json.get("aspect", "douyin"),
        "aspect_ratio": aspect_info,
        "episodes": all_episodes,
        "total_prompts": total_prompts
    }

def generate_episode_prompts(episode, style, aspect_info):
    """生成单集提示词"""
    episode_num = episode.get("episode", 1)
    shots = episode.get("shots", [])
    
    prompts = [generate_single_prompt(shot, style, aspect_info) for shot in shots]
    
    return {
        "episode": episode_num,
        "title": episode.get("title", ""),
        "total_shots": episode.get("total_shots", len(prompts)),
        "prompts": prompts,
        "total_prompts": len(prompts)
    }

def generate_single_prompt(shot, style, aspect_info):
    """生成单个镜头的即梦AI提示词"""
    shot_id = shot.get("shot_id", "")
    shot_type = shot.get("shot_type", "中景")
    movement = shot.get("camera_movement", "固定")
    duration = shot.get("duration", 6)
    location = shot.get("location", "")
    time = shot.get("time", "")
    weather = shot.get("weather", "")
    emotion = shot.get("emotion", "")
    dialogues = shot.get("dialogues", [])
    
    # 构建提示词
    parts = []
    parts.append(shot_type)
    parts.append(CAMERA_KEYWORDS.get(movement, "固定镜头"))
    if time and location:
        parts.append(f"{time}的{location}")
    elif location:
        parts.append(location)
    if weather:
        parts.append(weather)
    if shot.get("scene_summary"):
        parts.append(shot.get("scene_summary"))
    if shot.get("description"):
        parts.append(shot.get("description"))
    if emotion:
        emotion_map = {"紧张": "紧张氛围", "温馨": "温馨氛围", "悬疑": "悬疑氛围", "感动": "情感充沛", "激烈": "动感强烈", "平静": "平静自然"}
        parts.append(emotion_map.get(emotion, ""))
    
    # 画幅统一
    ratio_type = "竖屏画幅" if aspect_info["ratio"] == "9:16" else "横屏画幅"
    parts.extend([f"{aspect_info['ratio']}{ratio_type}", aspect_info["resolution"], get_style_desc(style)])
    
    prompt = "，".join(parts)
    
    # 台词
    dialogue_text = " | ".join([f"{d.get('character', '')}: {d.get('text', '')}" for d in dialogues]) if dialogues else ""
    
    return {
        "shot_id": shot_id,
        "scene_id": shot.get("scene_id", ""),
        "prompt": prompt,
        "duration": duration,
        "shot_type": shot_type,
        "camera_movement": movement,
        "camera_movement_keyword": CAMERA_KEYWORDS.get(movement, "固定镜头"),
        "location": location,
        "time": time,
        "weather": weather,
        "emotion": emotion,
        "aspect_ratio": aspect_info["ratio"],
        "resolution": aspect_info["resolution"],
        "parameters": {
            "duration": f"{duration}s",
            "resolution": aspect_info["resolution"],
            "aspect_ratio": aspect_info["ratio"],
            "fps": 30
        },
        "dialogue": dialogue_text,
        "negative_prompt": shot.get("negative_prompt", DEFAULT_NEGATIVE),
        "copy_paste": prompt,
        "generate_status": shot.get("generate_status", "pending")
    }

def get_style_desc(style):
    """获取风格描述"""
    styles = {
        "日系二次元": "日系动漫风格，柔和线条",
        "国漫写实": "中国漫画风格，电影质感",
        "美式卡通": "美式动画风格，夸张造型",
        "水墨风": "中国水墨画风格，留白意境",
        "韩漫画风": "韩系漫画风格，唯美细腻",
        "仿真人": "真人写实风格，高清细腻"
    }
    return styles.get(style, "高质量，电影感")

def main():
    parser = argparse.ArgumentParser(description="即梦AI提示词生成脚本 v3.0")
    parser.add_argument("--storyboard", type=str, required=True, help="分镜JSON文件路径")
    parser.add_argument("--aspect", type=str, default="auto", choices=["auto"] + list(ASPECT_RATIOS.keys()), help="目标画幅")
    parser.add_argument("--output", type=str, default="prompts.json", help="输出文件路径")
    
    args = parser.parse_args()
    
    with open(args.storyboard, 'r', encoding='utf-8') as f:
        storyboard = json.load(f)
    
    aspect = None if args.aspect == "auto" else args.aspect
    result = generate_prompts(storyboard, aspect)
    
    with open(args.output, 'w', encoding='utf-8') as f:
        json.dump(result, f, ensure_ascii=False, indent=2)
    
    print(json.dumps(result, ensure_ascii=False, indent=2))
    return 0

if __name__ == "__main__":
    sys.exit(main())
