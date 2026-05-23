#!/usr/bin/env python3
"""
AI漫剧剧本生成脚本 v3.0
一句话描述 → 完整剧本JSON（统一Schema v1.0）
"""

import argparse
import json
import sys
from datetime import datetime

SCHEMA_VERSION = "1.0"

# 画幅/平台定义
ASPECT_RATIOS = {
    "douyin": {"name": "抖音/快手竖屏", "ratio": "9:16", "resolution": "1080x1920"},
    "bilibili": {"name": "B站横屏", "ratio": "16:9", "resolution": "1920x1080"},
    "xiaohongshu": {"name": "小红书竖屏", "ratio": "9:16", "resolution": "1080x1920"},
    "youtube": {"name": "YouTube横屏", "ratio": "16:9", "resolution": "1920x1080"},
    "wechat": {"name": "微信公众号横屏", "ratio": "16:9", "resolution": "1920x1080"},
    "9_16": {"name": "竖屏通用", "ratio": "9:16", "resolution": "1080x1920"},
    "16_9": {"name": "横屏通用", "ratio": "16:9", "resolution": "1920x1080"},
    "1_1": {"name": "方形", "ratio": "1:1", "resolution": "1080x1080"}
}

# 类型模板
GENRE_TEMPLATES = {
    "都市": {"themes": ["职场", "爱情", "家庭"], "settings": ["高楼大厦", "咖啡厅", "地铁站"]},
    "玄幻": {"themes": ["修仙", "穿越", "异世界"], "settings": ["仙山", "大殿", "秘境"]},
    "校园": {"themes": ["青春", "暗恋", "学霸"], "settings": ["教室", "操场", "图书馆"]},
    "古风": {"themes": ["宫斗", "江湖", "武侠"], "settings": ["王府", "客栈", "山林"]},
    "科幻": {"themes": ["星际", "赛博", "末世"], "settings": ["太空站", "未来城市", "实验室"]},
    "甜宠": {"themes": ["霸道总裁", "暗恋成真", "契约恋爱"], "settings": ["豪华公寓", "公司", "海边"]},
    "悬疑": {"themes": ["推理", "惊悚", "复仇"], "settings": ["古宅", "废弃工厂", "医院"]},
    "逆袭": {"themes": ["废柴崛起", "打脸", "装逼"], "settings": ["破旧房屋", "竞技场", "修炼场"]},
    "武侠": {"themes": ["江湖恩怨", "武林秘籍", "门派争斗"], "settings": ["客栈", "山林", "悬崖"]}
}

def generate_outline(genre, theme, episodes, duration_per_episode, aspect, style):
    """生成剧本大纲"""
    aspect_info = ASPECT_RATIOS.get(aspect, ASPECT_RATIOS["douyin"])
    protagonists = [
        {"name": "主角A", "role": "protagonist", "gender": "male", 
         "appearance": "剑眉星目，气质冷峻", "personality": "外冷内热，重情重义"},
        {"name": "主角B", "role": "love_interest", "gender": "female",
         "appearance": "明眸皓齿，清新脱俗", "personality": "聪明伶俐，善良勇敢"}
    ]
    
    storylines = {
        "甜宠": ("一次意外，让原本毫无交集的两人命运交织。从相互误解到暗生情愫，经历重重考验后终成眷属。", "家族恩怨、身份差距、第三者插足"),
        "玄幻": ("平凡少年意外获得上古传承，踏上修仙之路。历经磨难，终成一代强者。", "宗门追杀、秘境危险、魔道侵蚀"),
        "都市": ("职场新人与高冷上司从对立到理解，在事业与爱情中共同成长。", "职场竞争、家庭压力、前任纠缠"),
        "悬疑": ("看似平静的表象下隐藏着惊人秘密，层层迷雾中真相逐渐浮出水面。", "身份谜团、幕后黑手、时间紧迫")
    }
    
    storyline, conflict = storylines.get(genre, (f"一段充满挑战与成长的故事，主角在困境中突破自我，收获爱情与荣耀。", "重重阻碍、强大对手、内心挣扎"))
    
    return {
        "title": f"{theme}系列漫剧",
        "genre": genre, "theme": theme, "style": style,
        "aspect": aspect, "aspect_ratio": aspect_info,
        "total_episodes": episodes, "duration_per_episode": f"{duration_per_episode}分钟",
        "protagonists": protagonists, "storyline": storyline,
        "main_conflict": conflict, "highlight": "成长蜕变、感人情节、圆满结局"
    }

def generate_episode(outline, episode_num, total_episodes):
    """生成单集剧本 - 每个场景生成完整分镜头"""
    scenes = []
    num_scenes = 6 + episode_num % 2
    
    for scene_idx in range(num_scenes):
        shots = []
        num_shots = 3 + scene_idx % 2
        
        for shot_idx in range(num_shots):
            shot = _generate_shot(outline, episode_num, scene_idx, shot_idx)
            shots.append(shot)
        
        scenes.append({
            "scene_id": f"E{episode_num:02d}S{scene_idx+1:02d}",
            "location": GENRE_TEMPLATES.get(outline["genre"], GENRE_TEMPLATES["都市"])["settings"][(episode_num * 2 + scene_idx) % 3],
            "time": ["清晨", "上午", "中午", "下午", "傍晚", "夜晚", "深夜"][scene_idx % 7],
            "weather": ["晴朗", "多云", "阴天", "小雨"][(scene_idx + episode_num) % 4],
            "scene_summary": _generate_scene_summary(outline, episode_num, scene_idx),
            "shots": shots
        })
    
    return {
        "episode": episode_num,
        "title": f"第{episode_num}集",
        "summary": f"第{episode_num}集剧情概要",
        "scenes": scenes,
        "total_shots": sum(len(s["shots"]) for s in scenes),
        "bgm_suggestion": "舒缓/紧张/温馨BGM"
    }

def _generate_shot(outline, ep, scene_idx, shot_idx):
    """生成单个镜头"""
    shot_types = ["远景", "全景", "中景", "近景", "特写"]
    movements = ["固定", "推镜头", "拉镜头", "摇镜头", "移镜头"]
    protagonist_a = outline["protagonists"][0]["name"]
    protagonist_b = outline["protagonists"][1]["name"]
    
    return {
        "shot_id": f"S{ep:02d}-{scene_idx+1:02d}-{shot_idx+1:02d}",
        "shot_type": shot_types[min(shot_idx, len(shot_types)-1)],
        "camera_movement": movements[(scene_idx + shot_idx) % len(movements)],
        "duration": [6, 6, 5, 4, 4][min(shot_idx, 4)],
        "description": f"场景描述{scene_idx}-{shot_idx}",
        "dialogues": [{"character": protagonist_a if shot_idx % 2 == 0 else protagonist_b, "text": f"台词内容{shot_idx}"}],
        "sound_effects": ["环境音"],
        "emotion": ["平静", "紧张", "温馨", "感动"][(ep + scene_idx + shot_idx) % 4]
    }

def _generate_scene_summary(outline, episode, scene_idx):
    """生成场景概要"""
    protagonist_a = outline["protagonists"][0]["name"]
    protagonist_b = outline["protagonists"][1]["name"]
    location = GENRE_TEMPLATES.get(outline["genre"], GENRE_TEMPLATES["都市"])["settings"][scene_idx % 3]
    summaries = [
        f"{protagonist_a}来到{location}，{protagonist_b}正好也在此处",
        f"两人在{location}偶遇，发生了一段有趣的对话",
        f"{protagonist_a}和{protagonist_b}一起在{location}经历了一些事情"
    ]
    return summaries[scene_idx % len(summaries)]

def main():
    parser = argparse.ArgumentParser(description="AI漫剧剧本生成脚本 v3.0")
    parser.add_argument("--idea", type=str, required=True, help="一句话故事创意")
    parser.add_argument("--genre", type=str, default="都市", choices=list(GENRE_TEMPLATES.keys()), help="剧本类型")
    parser.add_argument("--theme", type=str, default="", help="主题关键词")
    parser.add_argument("--style", type=str, default="国漫写实", choices=["日系二次元", "国漫写实", "美式卡通", "水墨风", "韩漫画风", "仿真人"], help="视觉风格")
    parser.add_argument("--aspect", type=str, default="douyin", choices=list(ASPECT_RATIOS.keys()), help="目标画幅/平台")
    parser.add_argument("--episodes", type=int, default=1, help="集数")
    parser.add_argument("--duration", type=int, default=1, help="每集时长(分钟)")
    parser.add_argument("--output", type=str, default="script.json", help="输出文件路径")
    
    args = parser.parse_args()
    theme = args.theme or args.genre
    
    # 生成剧本
    outline = generate_outline(args.genre, theme, args.episodes, args.duration, args.aspect, args.style)
    episodes = [generate_episode(outline, i+1, args.episodes) for i in range(args.episodes)]
    
    # 统一Schema输出
    result = {
        "schema_version": SCHEMA_VERSION,
        "status": "success",
        "meta": {
            "generator": "AI Comic Drama Producer",
            "version": "3.0",
            "created_at": datetime.now().isoformat(),
            "schema_version": SCHEMA_VERSION
        },
        "outline": outline,
        "episodes": episodes
    }
    
    # 写入文件
    with open(args.output, 'w', encoding='utf-8') as f:
        json.dump(result, f, ensure_ascii=False, indent=2)
    
    # 输出到stdout
    print(json.dumps(result, ensure_ascii=False, indent=2))
    return 0

if __name__ == "__main__":
    sys.exit(main())
