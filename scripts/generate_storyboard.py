#!/usr/bin/env python3
"""
AI漫剧分镜生成脚本 v3.0
剧本JSON → 分镜脚本JSON（统一Schema v1.0）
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
    "固定": "固定镜头",
    "推镜头": "推镜头, push in, zoom in",
    "拉镜头": "拉镜头, pull out, zoom out",
    "摇镜头": "摇镜头, pan left/right",
    "移镜头": "移镜头, dolly, tracking shot",
    "跟镜头": "跟镜头, follow shot",
    "升镜头": "升镜头, crane up",
    "降镜头": "降镜头, crane down",
    "环绕": "环绕镜头, orbit shot",
    "手持晃动": "手持晃动, handheld"
}

# 负面提示词
DEFAULT_NEGATIVE = "模糊, 变形, 扭曲, 多手, 多脚, 低分辨率, 水印, 文字, 噪点, 塑料质感, 过度光滑皮肤, 卡通风格, 动画风格"

def generate_storyboard(script_json, aspect_ratio="douyin"):
    """从剧本生成完整分镜"""
    outline = script_json.get("outline", {})
    episodes = script_json.get("episodes", [])
    aspect_info = ASPECT_RATIOS.get(aspect_ratio, ASPECT_RATIOS["douyin"])
    
    all_episodes = []
    total_shots = 0
    
    for episode in episodes:
        episode_storyboard = generate_episode_storyboard(episode, outline, aspect_info)
        all_episodes.append(episode_storyboard)
        total_shots += episode_storyboard["total_shots"]
    
    return {
        "schema_version": SCHEMA_VERSION,
        "status": "success",
        "meta": {
            "generator": "AI Comic Drama Producer",
            "version": "3.0",
            "created_at": datetime.now().isoformat(),
            "schema_version": SCHEMA_VERSION,
            "source_script": "script.json"
        },
        "project_title": outline.get("title", "未命名项目"),
        "style": outline.get("style", "国漫写实"),
        "aspect": aspect_ratio,
        "aspect_ratio": aspect_info,
        "episodes": all_episodes,
        "total_shots": total_shots
    }

def generate_episode_storyboard(episode, outline, aspect_info):
    """生成单集分镜 - 完整所有镜头"""
    episode_num = episode.get("episode", 1)
    scenes = episode.get("scenes", [])
    shots = []
    
    global_shot_idx = 1
    for scene in scenes:
        scene_shots = generate_scene_shots(scene, episode_num, global_shot_idx, outline, aspect_info)
        shots.extend(scene_shots)
        global_shot_idx += len(scene_shots)
    
    total_duration = sum(s.get("duration", 5) for s in shots)
    
    return {
        "episode": episode_num,
        "title": episode.get("title", ""),
        "total_shots": len(shots),
        "estimated_duration": f"{total_duration // 60}分{total_duration % 60}秒",
        "scenes_count": len(scenes),
        "shots": shots
    }

def generate_scene_shots(scene, episode_num, start_idx, outline, aspect_info):
    """生成场景分镜 - 完整所有镜头"""
    scene_shots = scene.get("shots", [])
    location = scene.get("location", "")
    time = scene.get("time", "")
    weather = scene.get("weather", "")
    scene_summary = scene.get("scene_summary", "")
    protagonists = outline.get("protagonists", [])
    protagonist_a = protagonists[0] if protagonists else {}
    protagonist_b = protagonists[1] if len(protagonists) > 1 else {}
    
    result = []
    for idx, shot in enumerate(scene_shots):
        shot_id = f"S{episode_num:02d}-{start_idx + idx:03d}"
        shot_type = shot.get("shot_type", "中景")
        movement = shot.get("camera_movement", "固定")
        duration = shot.get("duration", 5)
        emotion = shot.get("emotion", "")
        description = shot.get("description", "")
        dialogues = shot.get("dialogues", [])
        
        prompt = generate_seedance_prompt(
            shot_type, movement, location, time, weather,
            protagonist_a, protagonist_b, shot, aspect_info
        )
        
        result.append({
            "shot_id": shot_id,
            "scene_id": scene.get("scene_id", ""),
            "shot_type": shot_type,
            "camera_movement": movement,
            "camera_movement_keyword": CAMERA_KEYWORDS.get(movement, "固定镜头"),
            "duration": duration,
            "location": location,
            "time": time,
            "weather": weather,
            "scene_summary": scene_summary,
            "description": description,
            "dialogues": dialogues,
            "emotion": emotion,
            "seedance_prompt": prompt,
            "aspect_ratio": aspect_info["ratio"],
            "resolution": aspect_info["resolution"],
            "negative_prompt": DEFAULT_NEGATIVE,
            "generate_status": "pending"
        })
    
    return result

def generate_seedance_prompt(shot_type, movement, location, time, weather, protagonist_a, protagonist_b, shot, aspect_info):
    """生成即梦AI提示词"""
    parts = []
    
    # 角色
    if protagonist_a:
        parts.append(f"{protagonist_a.get('name', '')}({protagonist_a.get('appearance', '')})")
    
    # 景别和运镜
    parts.append(shot_type)
    parts.append(CAMERA_KEYWORDS.get(movement, "固定镜头"))
    
    # 时间地点天气
    if time and location:
        parts.append(f"{time}的{location}")
    elif location:
        parts.append(location)
    if weather:
        parts.append(weather)
    
    # 角色B
    if protagonist_b and shot.get("dialogues"):
        parts.append(f"{protagonist_b.get('name', '')}({protagonist_b.get('appearance', '')})")
    
    # 描述
    if shot.get("description"):
        parts.append(shot.get("description"))
    
    # 情绪
    emotion = shot.get("emotion", "")
    if emotion:
        emotion_map = {"紧张": "紧张氛围", "温馨": "温馨氛围", "悬疑": "悬疑氛围", "感动": "情感充沛", "激烈": "动感强烈", "平静": "平静自然"}
        parts.append(emotion_map.get(emotion, ""))
    
    # 画幅统一
    prompt = "，".join(parts)
    prompt += f"，{aspect_info['ratio']}画幅，{aspect_info['resolution']}，电影感，高质量"
    
    return prompt

def main():
    parser = argparse.ArgumentParser(description="AI漫剧分镜生成脚本 v3.0")
    parser.add_argument("--script", type=str, required=True, help="剧本JSON文件路径")
    parser.add_argument("--aspect", type=str, default="douyin", choices=list(ASPECT_RATIOS.keys()), help="目标画幅")
    parser.add_argument("--output", type=str, default="storyboard.json", help="输出文件路径")
    
    args = parser.parse_args()
    
    with open(args.script, 'r', encoding='utf-8') as f:
        script_json = json.load(f)
    
    result = generate_storyboard(script_json, args.aspect)
    
    with open(args.output, 'w', encoding='utf-8') as f:
        json.dump(result, f, ensure_ascii=False, indent=2)
    
    print(json.dumps(result, ensure_ascii=False, indent=2))
    return 0

if __name__ == "__main__":
    sys.exit(main())
