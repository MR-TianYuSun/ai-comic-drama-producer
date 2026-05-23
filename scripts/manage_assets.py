#!/usr/bin/env python3
"""
AI漫剧素材资产管理脚本
管理角色、场景、道具等素材资产，生成即梦AI角色档案建议
"""

import argparse
import json
import os
import sys
import hashlib
from datetime import datetime
from pathlib import Path

def scan_assets(directory):
    """扫描目录下的所有素材"""
    assets = {
        "characters": [],
        "scenes": [],
        "props": [],
        "other": []
    }
    
    supported_images = ['.jpg', '.jpeg', '.png', '.webp']
    
    for root, dirs, files in os.walk(directory):
        for file in files:
            ext = os.path.splitext(file)[1].lower()
            if ext not in supported_images:
                continue
            
            file_path = os.path.join(root, file)
            relative_path = os.path.relpath(file_path, directory)
            
            asset_info = {
                "filename": file,
                "path": relative_path,
                "full_path": file_path,
                "type": "image",
                "size": os.path.getsize(file_path),
                "hash": hashlib.md5(open(file_path, 'rb').read()).hexdigest()[:8]
            }
            
            # 分类
            path_lower = relative_path.lower()
            if "character" in path_lower or "role" in path_lower or "人物" in path_lower:
                assets["characters"].append(asset_info)
            elif "scene" in path_lower or "background" in path_lower or "场景" in path_lower:
                assets["scenes"].append(asset_info)
            elif "prop" in path_lower or "item" in path_lower or "道具" in path_lower:
                assets["props"].append(asset_info)
            else:
                assets["other"].append(asset_info)
    
    return assets

def generate_character_profiles(assets):
    """生成角色档案建议"""
    characters = assets.get("characters", [])
    
    profiles = []
    
    # 按文件名分组（同一角色的多张照片）
    character_groups = {}
    for char in characters:
        # 提取角色名前缀
        filename = char["filename"]
        # 假设命名格式：角色名_序号.扩展名 或 role_name_01.jpg
        name_parts = os.path.splitext(filename)[0].split("_")
        if len(name_parts) >= 1:
            char_key = name_parts[0].lower()
            if char_key not in character_groups:
                character_groups[char_key] = []
            character_groups[char_key].append(char)
    
    # 生成档案
    for char_key, char_images in character_groups.items():
        profile = {
            "profile_name": char_key.replace("-", " ").title(),
            "source_images": [img["relative_path"] for img in char_images],
            "image_count": len(char_images),
            "usage": "建议在即梦AI角色管理中创建角色档案",
            "consistency_tips": [
                "生成时使用 @角色名 引用保持一致性",
                "同场景尽量使用相同服装/姿态的参考图",
                "避免跨剧集更换角色参考图"
            ]
        }
        profiles.append(profile)
    
    return profiles

def generate_scene_library(assets):
    """生成场景库建议"""
    scenes = assets.get("scenes", [])
    
    library = []
    for scene in scenes:
        scene_entry = {
            "scene_name": os.path.splitext(scene["filename"])[0],
            "path": scene["relative_path"],
            "usage": "生成同场景镜头时使用 @场景图 引用背景",
            "angles": ["正面", "侧面", "背面", "俯视", "仰视"],
            "time_variants": ["白天", "傍晚", "夜晚"]
        }
        library.append(scene_entry)
    
    return library

def generate_asset_index(assets, profiles, scene_library):
    """生成完整资产索引"""
    return {
        "status": "success",
        "scan_time": datetime.now().isoformat(),
        "summary": {
            "total_characters": len(assets.get("characters", [])),
            "total_scenes": len(assets.get("scenes", [])),
            "total_props": len(assets.get("props", [])),
            "total_other": len(assets.get("other", []))
        },
        "character_profiles": profiles,
        "scene_library": scene_library,
        "usage_guide": {
            "character_reference": "@角色名 的人物作为主体",
            "scene_reference": "@场景图 的背景",
            "style_reference": "@风格图 的画风",
            "max_characters_per_prompt": "9张",
            "max_scenes_per_prompt": "9张"
        }
    }

def main():
    parser = argparse.ArgumentParser(description="AI漫剧素材资产管理脚本")
    parser.add_argument("--upload_dir", type=str, required=True,
                        help="素材目录路径")
    parser.add_argument("--output", type=str, default="assets_index.json",
                        help="输出索引文件路径")
    parser.add_argument("--auto_tag", action="store_true",
                        help="自动标记素材类型（基于文件名）")
    
    args = parser.parse_args()
    
    # 检查目录
    if not os.path.exists(args.upload_dir):
        print(json.dumps({
            "status": "error",
            "message": f"目录不存在: {args.upload_dir}"
        }, ensure_ascii=False))
        return 1
    
    # 扫描素材
    assets = scan_assets(args.upload_dir)
    
    # 生成角色档案
    profiles = generate_character_profiles(assets)
    
    # 生成场景库
    scene_library = generate_scene_library(assets)
    
    # 生成完整索引
    index = generate_asset_index(assets, profiles, scene_library)
    
    # 写入文件
    with open(args.output, 'w', encoding='utf-8') as f:
        json.dump(index, f, ensure_ascii=False, indent=2)
    
    # 输出JSON到stdout
    print(json.dumps(index, ensure_ascii=False, indent=2))
    
    return 0

if __name__ == "__main__":
    sys.exit(main())
