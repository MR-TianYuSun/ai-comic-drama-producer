# AI漫剧制作脚本使用指南

## 目录
- [脚本概览](#脚本概览)
- [generate_script.py](#generate_scriptpy)
- [generate_storyboard.py](#generate_storyboardpy)
- [generate_prompts.py](#generate_promptspy)
- [manage_assets.py](#manage_assetspy)
- [synthesize_video.py](#synthesize_videopy)
- [batch_generate.py](#batch_generatepy)

---

## 脚本概览

| 脚本 | 职责 | 输入 | 输出 |
|------|------|------|------|
| generate_script.py | 一句话→完整剧本 | --idea, --genre | script_output.json |
| generate_storyboard.py | 剧本→分镜脚本 | script_output.json | storyboard_output.json |
| generate_prompts.py | 分镜→即梦AI提示词 | storyboard_output.json | prompts_output.json |
| manage_assets.py | 素材资产管理 | --upload_dir | assets_index.json |
| synthesize_video.py | 素材→成片 | clips.json | final_video.mp4 |
| batch_generate.py | 批量生成调度 | prompts_output.json | batch_report.json |

---

## generate_script.py

### 功能
将用户的一句话想法自动生成完整的AI漫剧剧本。

### 参数
```
--idea          一句话故事想法（必需）
--genre         漫剧类型（默认：都市）
--episodes      集数（默认：3）
--duration      单集时长，分钟（默认：2）
--style         风格偏好（默认：国漫写实）
--output        输出文件路径（默认：script_output.json）
```

### 支持的类型
- 都市、玄幻、校园、古风、科幻、甜宠、悬疑、逆袭、武侠

### 支持的风格
- 日系二次元、国漫写实、美式卡通、水墨风、韩漫画风、仿真人

### 使用示例
```bash
# 生成都市甜宠漫剧剧本
python scripts/generate_script.py \
  --idea "霸道总裁与职场新人从相互讨厌到相爱" \
  --genre "甜宠" \
  --episodes 3 \
  --duration 2 \
  --style "国漫写实" \
  --output "script_output.json"

# 生成玄幻修仙漫剧
python scripts/generate_script.py \
  --idea "少年获得上古传承，修炼成仙" \
  --genre "玄幻" \
  --episodes 5 \
  --output "xuanhuan_script.json"
```

### 输出格式
```json
{
  "status": "success",
  "outline": {
    "title": "xxx",
    "genre": "甜宠",
    "protagonists": [...],
    "storyline": "...",
    "main_conflict": "..."
  },
  "episodes": [
    {
      "episode": 1,
      "title": "命运的相遇",
      "scenes": [...],
      "bgm_suggestion": "..."
    }
  ]
}
```

---

## generate_storyboard.py

### 功能
将剧本自动拆分为专业分镜脚本，包含景别、运镜、时长等详细信息。

### 参数
```
--script    剧本JSON文件路径（必需）
--template  分镜模板（默认：standard）
--output    输出文件路径（默认：storyboard_output.json）
```

### 景别说明
| 景别 | 描述 | 适用场景 |
|------|------|----------|
| 远景 | 展示大场景，人物占10%以下 | 开场、环境展示 |
| 全景 | 展示人物全身及周围环境 | 动作场景 |
| 中景 | 展示膝盖以上 | 对话、常规叙事 |
| 近景 | 展示腰部以上 | 情绪表达 |
| 特写 | 展示头部或局部细节 | 情感高潮 |
| 大特写 | 细节极致放大 | 强调、悬念 |

### 运镜方式
| 运镜 | 效果 | Seedance关键词 |
|------|------|----------------|
| 固定 | 镜头静止 | 固定镜头 |
| 推镜头 | 从远到近聚焦 | 推镜头, push in |
| 拉镜头 | 从近到远展示 | 拉镜头, pull out |
| 摇镜头 | 左右/上下旋转 | 左摇/右摇, pan |
| 移镜头 | 平行移动跟随 | 移镜头, dolly |
| 跟镜头 | 跟随主体运动 | 跟镜头, follow |
| 升镜头 | 从低到高俯瞰 | 升镜头, crane up |
| 降镜头 | 从高到低展现 | 降镜头, crane down |
| 环绕 | 围绕主体旋转 | 环绕镜头, orbit |
| 手持晃动 | 纪实感/紧张感 | 手持晃动, handheld |

### 使用示例
```bash
# 生成分镜脚本
python scripts/generate_storyboard.py \
  --script "script_output.json" \
  --template "standard" \
  --output "storyboard_output.json"
```

---

## generate_prompts.py

### 功能
将分镜脚本转换为即梦AI可执行的高质量提示词。

### 参数
```
--storyboard  分镜JSON文件路径（必需）
--characters  角色素材JSON文件（可选）
--scenes      场景素材JSON文件（可选）
--output      输出文件路径（默认：prompts_output.json）
```

### @素材引用语法
| 类型 | 正确写法 | 用途 |
|------|----------|------|
| 图片-主体 | `@图片1 的人物作为主体` | 人物主体 |
| 图片-背景 | `@图片2 的背景` | 场景背景 |
| 图片-风格 | `@图片3 的画风` | 风格迁移 |

### 使用示例
```bash
# 生成即梦AI提示词
python scripts/generate_prompts.py \
  --storyboard "storyboard_output.json" \
  --characters "assets_index.json" \
  --output "prompts_output.json"

# 无素材时
python scripts/generate_prompts.py \
  --storyboard "storyboard_output.json" \
  --output "prompts_output.json"
```

### 输出格式
```json
{
  "status": "success",
  "episodes": [
    {
      "episode": 1,
      "prompts": [
        {
          "shot_id": "S01-001",
          "prompt": "中景，推镜头，人物作为主体...",
          "duration": 6,
          "parameters": {
            "duration": "6s",
            "resolution": "1080p",
            "aspect_ratio": "9:16"
          },
          "copy_paste": "可直接复制到即梦AI"
        }
      ]
    }
  ]
}
```

---

## manage_assets.py

### 功能
扫描管理素材资产，自动识别角色、场景、道具，生成即梦AI角色档案建议。

### 参数
```
--upload_dir  素材目录路径（必需）
--output      输出索引文件（默认：assets_index.json）
--auto_tag    自动标记素材类型
```

### 使用示例
```bash
# 扫描素材目录
python scripts/manage_assets.py \
  --upload_dir "./materials" \
  --output "assets_index.json"

# 带自动标记
python scripts/manage_assets.py \
  --upload_dir "./materials" \
  --auto_tag \
  --output "assets_index.json"
```

### 素材目录结构建议
```
materials/
├── characters/
│   ├── alice_01.png  # 角色A正面
│   ├── alice_02.png  # 角色A侧面
│   ├── bob_01.png    # 角色B正面
│   └── bob_02.png    # 角色B全身
├── scenes/
│   ├── cafe_day.png  # 咖啡厅白天
│   ├── cafe_night.png # 咖啡厅夜晚
│   └── office.png    # 办公室
└── props/
    └── flower.png    # 道具：花束
```

---

## synthesize_video.py

### 功能
将视频片段、配音、BGM、字幕合成为最终成片。

### 参数
```
--clips      视频片段JSON文件或JSON字符串（必需）
--audio      音频配置JSON文件（可选）
--subtitle   字幕文件路径（SRT格式）（可选）
--output     输出文件路径（默认：output/comic_drama.mp4）
--platform   目标平台（默认：douyin）
```

### 平台参数
| 平台 | 分辨率 | 宽高比 | 码率 |
|------|--------|--------|------|
| 抖音/快手 | 1080x1920 | 9:16 | 2M |
| B站 | 1920x1080 | 16:9 | 4M |
| 小红书 | 1080x1920 | 9:16 | 2M |
| YouTube | 1920x1080 | 16:9 | 8M |

### 使用示例
```bash
# 合成视频
python scripts/synthesize_video.py \
  --clips "clips.json" \
  --audio "audio_config.json" \
  --subtitle "subtitle.srt" \
  --output "output/final_video.mp4" \
  --platform "douyin"

# 直接传入JSON
python scripts/synthesize_video.py \
  --clips '[{"video_path": "clip1.mp4"}, {"video_path": "clip2.mp4"}]' \
  --output "output/final.mp4"
```

### clips.json格式
```json
[
  {
    "video_path": "clip1.mp4",
    "duration": 6,
    "audio": "clip1_audio.mp3"
  },
  {
    "video_path": "clip2.mp4",
    "duration": 8,
    "audio": null
  }
]
```

---

## batch_generate.py

### 功能
批量生成分镜素材，支持并行处理和失败重试。

### 参数
```
--prompts   提示词JSON文件路径（必需）
--parallel  并行生成数量（默认：3）
--retry     失败重试次数（默认：2）
--output    输出报告文件（默认：batch_report.json）
```

### 使用示例
```bash
# 批量生成
python scripts/batch_generate.py \
  --prompts "prompts_output.json" \
  --parallel 3 \
  --retry 2 \
  --output "batch_report.json"

# 高并发
python scripts/batch_generate.py \
  --prompts "prompts_output.json" \
  --parallel 5 \
  --output "batch_report.json"
```

### 输出报告
```json
{
  "status": "completed",
  "summary": {
    "total_shots": 30,
    "success_count": 28,
    "failed_count": 2,
    "success_rate": "93.3%",
    "total_duration_seconds": "45.2s"
  },
  "failed_shots": [...]
}
```

---

## 完整工作流示例

```bash
# 1. 生成剧本
python scripts/generate_script.py \
  --idea "穿越到古代成为王妃" \
  --genre "古风" \
  --episodes 3 \
  --output "script.json"

# 2. 生成分镜
python scripts/generate_storyboard.py \
  --script "script.json" \
  --output "storyboard.json"

# 3. 生成即梦AI提示词
python scripts/generate_prompts.py \
  --storyboard "storyboard.json" \
  --output "prompts.json"

# 4. 批量生成视频（调用即梦AI）
python scripts/batch_generate.py \
  --prompts "prompts.json" \
  --parallel 3 \
  --output "report.json"

# 5. 合成最终成片
python scripts/synthesize_video.py \
  --clips "clips.json" \
  --output "final.mp4" \
  --platform "douyin"
```

---

## 依赖说明

| 依赖 | 版本 | 用途 |
|------|------|------|
| Python | 3.8+ | 运行环境 |
| ffmpeg | 最新版 | 视频合成（仅synthesize_video.py需要） |

安装FFmpeg：
```bash
# macOS
brew install ffmpeg

# Ubuntu/Debian
sudo apt install ffmpeg

# Windows
# 下载 https://ffmpeg.org/download.html
```
