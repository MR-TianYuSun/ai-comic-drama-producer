# AI漫剧制作 JSON Schema 规范

## 概述

本规范定义了AI漫剧制作全流程中各脚本间的JSON数据交换格式，确保无缝衔接。

---

## 剧本Schema (Script Schema)

**来源**: `generate_script.py`
**输入**: 用户一句话描述
**输出**: 完整剧本JSON

```json
{
  "schema_version": "1.0",
  "status": "success",
  "meta": {
    "generator": "AI Comic Drama Producer",
    "version": "3.0",
    "created_at": "2024-01-01T00:00:00Z",
    "schema_version": "1.0"
  },
  "outline": {
    "title": "作品标题",
    "genre": "古风",
    "theme": "穿越",
    "style": "国漫写实",
    "aspect": "douyin",
    "aspect_ratio": {
      "name": "抖音/快手竖屏",
      "ratio": "9:16",
      "resolution": "1080x1920"
    },
    "total_episodes": 3,
    "duration_per_episode": "1分钟",
    "protagonists": [
      {
        "name": "主角A",
        "role": "protagonist",
        "gender": "male",
        "appearance": "剑眉星目，气质冷峻",
        "personality": "外冷内热，重情重义"
      }
    ],
    "storyline": "剧情概要",
    "main_conflict": "主要冲突",
    "highlight": "高光时刻"
  },
  "episodes": [
    {
      "episode": 1,
      "title": "第一集标题",
      "summary": "剧情摘要",
      "scenes": [
        {
          "scene_id": "E01S01",
          "location": "场景地点",
          "time": "时间",
          "weather": "天气",
          "scene_summary": "场景概要",
          "shots": [
            {
              "shot_id": "S01-01-01",
              "shot_type": "远景",
              "camera_movement": "固定",
              "duration": 6,
              "description": "镜头描述",
              "dialogues": [
                {"character": "角色", "text": "台词"}
              ],
              "sound_effects": ["音效"],
              "emotion": "平静"
            }
          ]
        }
      ],
      "total_shots": 24,
      "bgm_suggestion": "BGM建议"
    }
  ]
}
```

---

## 分镜Schema (Storyboard Schema)

**来源**: `generate_storyboard.py`
**输入**: 剧本JSON
**输出**: 分镜脚本JSON

```json
{
  "schema_version": "1.0",
  "status": "success",
  "meta": {
    "generator": "AI Comic Drama Producer",
    "version": "3.0",
    "created_at": "2024-01-01T00:00:00Z",
    "schema_version": "1.0",
    "source_script": "script.json"
  },
  "project_title": "作品标题",
  "style": "国漫写实",
  "aspect": "douyin",
  "aspect_ratio": {
    "name": "抖音/快手竖屏",
    "ratio": "9:16",
    "resolution": "1080x1920"
  },
  "episodes": [
    {
      "episode": 1,
      "title": "第一集标题",
      "total_shots": 24,
      "estimated_duration": "2分30秒",
      "scenes_count": 7,
      "shots": [
        {
          "shot_id": "S01-001",
          "scene_id": "E01S01",
          "shot_type": "远景",
          "camera_movement": "固定",
          "camera_movement_keyword": "固定镜头",
          "duration": 6,
          "location": "王府",
          "time": "清晨",
          "weather": "晴朗",
          "scene_summary": "场景概要",
          "description": "镜头描述",
          "dialogues": [
            {"character": "角色", "text": "台词"}
          ],
          "emotion": "平静",
          "seedance_prompt": "即梦AI提示词",
          "aspect_ratio": "9:16",
          "resolution": "1080x1920",
          "negative_prompt": "负面提示词",
          "generate_status": "pending"
        }
      ]
    }
  ],
  "total_shots": 24
}
```

---

## 提示词Schema (Prompts Schema)

**来源**: `generate_prompts.py`
**输入**: 分镜JSON
**输出**: 即梦AI提示词JSON

```json
{
  "schema_version": "1.0",
  "status": "success",
  "meta": {
    "generator": "AI Comic Drama Producer",
    "version": "3.0",
    "created_at": "2024-01-01T00:00:00Z",
    "schema_version": "1.0",
    "source_storyboard": "storyboard.json"
  },
  "project_title": "作品标题",
  "style": "国漫写实",
  "aspect": "douyin",
  "aspect_ratio": {
    "name": "抖音/快手竖屏",
    "ratio": "9:16",
    "resolution": "1080x1920"
  },
  "episodes": [
    {
      "episode": 1,
      "title": "第一集标题",
      "total_shots": 24,
      "prompts": [
        {
          "shot_id": "S01-001",
          "scene_id": "E01S01",
          "prompt": "完整提示词文本",
          "duration": 6,
          "shot_type": "远景",
          "camera_movement": "固定",
          "camera_movement_keyword": "固定镜头",
          "location": "王府",
          "time": "清晨",
          "weather": "晴朗",
          "emotion": "平静",
          "aspect_ratio": "9:16",
          "resolution": "1080x1920",
          "parameters": {
            "duration": "6s",
            "resolution": "1080x1920",
            "aspect_ratio": "9:16",
            "fps": 30
          },
          "dialogue": "角色: 台词",
          "negative_prompt": "负面提示词",
          "copy_paste": "可直接复制的提示词",
          "generate_status": "pending"
        }
      ],
      "total_prompts": 24
    }
  ],
  "total_prompts": 24
}
```

---

## 批量生成报告Schema (Batch Report Schema)

**来源**: `batch_generate.py`
**输入**: 提示词JSON
**输出**: 生成报告JSON

```json
{
  "schema_version": "1.0",
  "status": "completed",
  "meta": {
    "generator": "AI Comic Drama Producer",
    "version": "3.0",
    "created_at": "2024-01-01T00:00:00Z",
    "schema_version": "1.0",
    "source_prompts": "prompts.json",
    "checkpoint_file": "batch_checkpoint.json"
  },
  "summary": {
    "total_shots": 24,
    "success_count": 22,
    "failed_count": 2,
    "skipped_count": 0,
    "success_rate": "91.7%",
    "total_duration_seconds": "45.2s",
    "average_per_shot": "1.9s",
    "parallel": 3,
    "retry": 2
  },
  "progress": {
    "current": 24,
    "total": 24,
    "percentage": 100,
    "current_episode": 1,
    "current_shot": 24
  },
  "results": [
    {
      "shot_id": "S01-001",
      "episode": 1,
      "status": "success",
      "video_path": "generated/S01-001.mp4",
      "thumbnail_path": "generated/S01-001_thumb.jpg",
      "prompt": "提示词",
      "duration": 6,
      "generated_at": "2024-01-01T00:00:00Z",
      "retry_count": 0
    }
  ],
  "failed_shots": [
    {
      "shot_id": "S01-010",
      "episode": 1,
      "error": "错误信息",
      "retry_count": 2,
      "last_retry_at": "2024-01-01T00:00:00Z"
    }
  ],
  "checkpoints": [
    {
      "shot_id": "S01-001",
      "completed_at": "2024-01-01T00:00:00Z",
      "video_path": "generated/S01-001.mp4"
    }
  ],
  "completed_at": "2024-01-01T00:00:00Z"
}
```

---

## 合成结果Schema (Synthesis Result Schema)

**来源**: `synthesize_video.py`
**输入**: 批量生成结果 + 音频配置
**输出**: 合成结果JSON

```json
{
  "schema_version": "1.0",
  "status": "success",
  "meta": {
    "generator": "AI Comic Drama Producer",
    "version": "3.0",
    "created_at": "2024-01-01T00:00:00Z",
    "schema_version": "1.0",
    "source_batch_report": "batch_report.json"
  },
  "output": {
    "video_path": "output/comic_drama.mp4",
    "thumbnail_path": "output/comic_drama_thumb.jpg",
    "platform": "douyin",
    "resolution": "1080x1920",
    "fps": 30,
    "bitrate": "2M",
    "duration_seconds": 150,
    "file_size_mb": 37.5
  },
  "clips": [
    {
      "shot_id": "S01-001",
      "video_path": "generated/S01-001.mp4",
      "duration": 6,
      "order": 1
    }
  ],
  "audio": {
    "dubbing": "audio/dubbing.mp3",
    "bgm": "audio/bgm.mp3",
    "sfx": "audio/sfx.mp3"
  },
  "subtitle": {
    "enabled": true,
    "file": "subtitle/episode1.srt"
  }
}
```

---

## 数据流图

```
┌─────────────────────────────────────────────────────────────────┐
│  generate_script.py                                             │
│  输入: --idea --genre --aspect                                  │
│  输出: script.json (剧本Schema)                                  │
└─────────────────────────────────────────────────────────────────┘
                              ↓
┌─────────────────────────────────────────────────────────────────┐
│  generate_storyboard.py                                         │
│  输入: --script script.json (剧本Schema)                         │
│  输出: storyboard.json (分镜Schema)                              │
└─────────────────────────────────────────────────────────────────┘
                              ↓
┌─────────────────────────────────────────────────────────────────┐
│  generate_prompts.py                                            │
│  输入: --storyboard storyboard.json (分镜Schema)                 │
│  输出: prompts.json (提示词Schema)                               │
└─────────────────────────────────────────────────────────────────┘
                              ↓
┌─────────────────────────────────────────────────────────────────┐
│  batch_generate.py                                               │
│  输入: --prompts prompts.json (提示词Schema)                     │
│  输出: batch_report.json (批量报告Schema)                        │
└─────────────────────────────────────────────────────────────────┘
                              ↓
┌─────────────────────────────────────────────────────────────────┐
│  synthesize_video.py                                             │
│  输入: --clips batch_report.json (批量报告Schema)                │
│  输出: synthesis_result.json (合成结果Schema)                    │
└─────────────────────────────────────────────────────────────────┘
```

---

## 关键字段说明

| 字段 | 类型 | 说明 |
|------|------|------|
| `schema_version` | string | Schema版本号，用于兼容性检查 |
| `status` | string | 状态: success/error/pending |
| `shot_id` | string | 镜头ID，格式: `S{集}-{序号}` |
| `scene_id` | string | 场景ID，格式: `E{集}S{场}` |
| `generate_status` | string | 生成状态: pending/generating/completed/failed |
| `aspect_ratio` | object | 画幅信息: ratio(比例), resolution(分辨率) |
| `checkpoint_file` | string | 断点续传检查点文件路径 |

---

## 断点续传机制

每个脚本支持断点续传：
1. 生成检查点文件 `*_checkpoint.json`
2. 重启时读取检查点，跳过已完成任务
3. 支持 `--resume` 参数恢复执行

检查点文件格式：
```json
{
  "script": "batch_generate.py",
  "last_shot_id": "S01-015",
  "completed_shots": ["S01-001", "S01-002", ...],
  "failed_shots": ["S01-010"],
  "updated_at": "2024-01-01T00:00:00Z"
}
```
