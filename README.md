# AI漫剧制作专家

> 一句话生成完整AI漫剧：从剧本创作到即梦AI出片的全流程自动化工具

## 项目概述

AI漫剧制作专家是一款面向内容创作者的智能工具，专注于将用户的简单想法自动转化为专业的AI漫剧作品。通过集成剧本生成、分镜设计、提示词优化、批量生成和视频合成等能力，实现"一句话→完整漫剧"的端到端自动化。

### 核心价值

- **零门槛创作**：无需专业背景，一句话即可生成漫剧
- **完整分镜输出**：告别关键镜头，每集生成20+完整分镜
- **多平台适配**：抖音/B站/小红书，自动统一画幅
- **断点续传**：批量生成中断无忧，自动保存进度

## 功能特性

### 1. 一键生成剧本

根据用户输入的一句话想法，自动生成结构完整的漫剧剧本。

**支持类型**：古风穿越、甜宠爱情、都市异能、悬疑推理、搞笑日常等

**输出内容**：
- 标题与题材定位
- 角色设定（姓名/外貌/性格）
- 分集剧情大纲
- 场景对白

### 2. 完整分镜设计

生成非关键镜头的完整分镜脚本，确保故事连贯性。

**分镜元素**：
- 镜头编号与景别
- 机位角度与运镜
- 画面描述
- 对白与情绪标注
- 即梦AI专用提示词

**输出规范**：
- 每集20-24个完整镜头
- 3-4个镜头/场景
- 统一画幅比例

### 3. 画幅统一

自动适配目标平台的最佳画幅规格。

| 平台 | 画幅 | 分辨率 | 适用场景 |
|------|------|--------|----------|
| 抖音 | 9:16 竖屏 | 1080x1920 | 短视频/短剧 |
| 快手 | 9:16 竖屏 | 1080x1920 | 短视频/短剧 |
| 小红书 | 9:16 竖屏 | 1080x1920 | 种草/剧情 |
| B站 | 16:9 横屏 | 1920x1080 | 番剧/教程 |
| YouTube | 16:9 横屏 | 1920x1080 | 长视频 |

### 4. 即梦AI提示词

针对即梦AI模型优化的专业提示词，包含：

- **画面描述**：主体/场景/服饰/光效
- **运镜指令**：推/拉/摇/移/跟/固定
- **负面提示词**：避免水印/模糊/变形
- **素材引用**：@角色立绘/@场景图

### 5. 批量生成与断点续传

- 并行生成多个素材
- 实时进度跟踪
- 中断后自动续传
- 失败自动重试

### 6. 视频合成

- 素材自动拼接
- 转场效果
- 字幕压制
- 背景音乐

## 目录结构

```
ai-comic-drama-producer/
├── SKILL.md                      # 技能入口与使用指南
├── scripts/                      # 可执行脚本
│   ├── generate_script.py        # 剧本生成
│   ├── generate_storyboard.py     # 分镜设计
│   ├── generate_prompts.py        # 提示词生成
│   ├── batch_generate.py          # 批量生成
│   ├── synthesize_video.py        # 视频合成
│   └── manage_assets.py          # 素材管理
├── references/                   # 参考文档
│   ├── json-schema.md             # JSON数据规范
│   ├── script-guide.md            # 脚本使用手册
│   ├── prompt-templates.md        # 提示词模板库
│   └── asset-management.md        # 素材管理规范
└── assets/                       # 资源文件
    └── templates/                 # 模板文件
```

## 快速开始

### 环境要求

- Python 3.10+
- FFmpeg（视频合成用）
- 即梦AI账号（素材生成用）

### 安装

```bash
# 克隆项目
git clone <repository_url>
cd ai-comic-drama-producer

# 安装依赖
pip install -r requirements.txt
```

### 使用流程

#### 方式一：引导模式（推荐）

```
用户: 帮我做穿越甜宠漫剧

智能体: 请告诉我：
  1. 目标平台？(抖音/快手/B站/小红书)
  2. 集数？(1-10集)
  3. 每集时长？(1-3分钟)

用户: 抖音，3集，每集1分钟

[生成剧本] → [确认剧本] → [生成分镜] → [确认分镜] → [生成提示词] → [确认提示词] → [批量生成] → [合成成片]
```

#### 方式二：极速模式

```bash
# 一句话生成完整漫剧
python scripts/generate_script.py \
  --idea "现代女孩穿越古代成为王妃" \
  --genre "古风" \
  --episodes 3 \
  --aspect "douyin" \
  --output "script.json"
```

#### 方式三：分步执行

```bash
# Step 1: 生成剧本
python scripts/generate_script.py --idea "..." --genre "..." --episodes 1 --aspect "douyin" --output "script.json"

# Step 2: 生成分镜
python scripts/generate_storyboard.py --script "script.json" --aspect "douyin" --output "storyboard.json"

# Step 3: 生成提示词
python scripts/generate_prompts.py --storyboard "storyboard.json" --aspect "auto" --output "prompts.json"

# Step 4: 批量生成素材
python scripts/batch_generate.py --prompts "prompts.json" --parallel 3 --resume --output "report.json"

# Step 5: 合成视频
python scripts/synthesize_video.py --clips "report.json" --platform "douyin" --output "final.mp4"
```

## 脚本详解

### generate_script.py

**功能**：根据用户想法生成完整剧本

**参数**：
| 参数 | 必填 | 说明 | 示例 |
|------|------|------|------|
| --idea | 是 | 故事想法 | "现代女孩穿越古代成为王妃" |
| --genre | 是 | 题材类型 | "古风"/"现言"/"悬疑" |
| --theme | 否 | 主题标签 | "甜宠"/"虐恋"/"搞笑" |
| --episodes | 否 | 集数(默认1) | 3 |
| --duration | 否 | 每集时长(分钟,默认1) | 1 |
| --style | 否 | 画风(默认国漫写实) | "国漫写实"/"日漫"/"写实" |
| --aspect | 否 | 画幅(默认douyin) | "douyin"/"bilibili"/"auto" |
| --output | 是 | 输出JSON路径 | "script.json" |

**输出**：标准剧本JSON，包含角色、场景、对白

### generate_storyboard.py

**功能**：将剧本转换为完整分镜脚本

**参数**：
| 参数 | 必填 | 说明 | 示例 |
|------|------|------|------|
| --script | 是 | 剧本JSON路径 | "script.json" |
| --aspect | 否 | 画幅(默认douyin) | "douyin"/"16:9" |
| --output | 是 | 输出JSON路径 | "storyboard.json" |

**输出**：分镜JSON，包含24个完整镜头及即梦AI提示词

### generate_prompts.py

**功能**：生成分镜对应的即梦AI提示词

**参数**：
| 参数 | 必填 | 说明 | 示例 |
|------|------|------|------|
| --storyboard | 是 | 分镜JSON路径 | "storyboard.json" |
| --aspect | 否 | 画幅(默认auto) | "auto"/"douyin" |
| --output | 是 | 输出JSON路径 | "prompts.json" |

**输出**：提示词JSON，包含可复制的即梦AI指令

### batch_generate.py

**功能**：批量生成素材，支持断点续传

**参数**：
| 参数 | 必填 | 说明 | 示例 |
|------|------|------|------|
| --prompts | 是 | 提示词JSON路径 | "prompts.json" |
| --parallel | 否 | 并行数(默认3) | 5 |
| --retry | 否 | 重试次数(默认3) | 3 |
| --resume | 否 | 断点续传 | 添加此参数启用 |
| --checkpoint | 否 | 检查点文件 | "checkpoint.json" |
| --output | 是 | 报告JSON路径 | "report.json" |

**输出**：生成报告JSON，包含素材路径和状态

### synthesize_video.py

**功能**：将素材合成最终成片

**参数**：
| 参数 | 必填 | 说明 | 示例 |
|------|------|------|------|
| --clips | 是 | 报告JSON路径 | "report.json" |
| --platform | 否 | 目标平台 | "douyin"/"bilibili" |
| --output | 是 | 输出视频路径 | "final.mp4" |
| --format | 否 | 格式(默认mp4) | "mp4"/"mov" |
| --quality | 否 | 质量(默认high) | "high"/"medium" |

**输出**：最终成片MP4

### manage_assets.py

**功能**：管理角色立绘、场景图等素材资产

**参数**：
| 参数 | 必填 | 说明 | 示例 |
|------|------|------|------|
| --upload_dir | 是 | 素材目录 | "./assets" |
| --index | 否 | 输出索引文件 | "index.json" |
| --auto_tag | 否 | 自动标签 | 添加此参数启用 |

**输出**：素材索引JSON，便于分镜时引用

## 数据规范

### JSON Schema 版本

所有脚本输出遵循统一的JSON Schema v1.0标准，确保脚本间无缝衔接。

详见：[references/json-schema.md](references/json-schema.md)

### 核心字段

```json
{
  "schema_version": "1.0",
  "status": "success",
  "meta": {
    "generator": "ai-comic-drama-producer",
    "version": "1.0.0",
    "created_at": "ISO8601时间戳",
    "schema_version": "1.0"
  },
  "aspect_ratio": {
    "name": "douyin",
    "ratio": "9:16",
    "resolution": "1080x1920"
  }
}
```

## 工作流程

```
┌─────────────────────────────────────────────────────────────┐
│  用户输入：一句话想法                                           │
│  "帮我做穿越甜宠漫剧，抖音竖屏，3集"                             │
└─────────────────────────────────────────────────────────────┘
                              ↓
┌─────────────────────────────────────────────────────────────┐
│  Step 1: 剧本生成 (generate_script.py)                       │
│  输入: idea + genre + episodes                               │
│  输出: 结构化剧本JSON                                          │
└─────────────────────────────────────────────────────────────┘
                              ↓
┌─────────────────────────────────────────────────────────────┐
│  Step 2: 分镜设计 (generate_storyboard.py)                    │
│  输入: 剧本JSON                                               │
│  输出: 24个完整分镜JSON                                        │
│  * 每个场景3-4个镜头（非关键镜头）                               │
│  * 统一画幅9:16                                               │
│  * 包含即梦AI提示词                                           │
└─────────────────────────────────────────────────────────────┘
                              ↓
┌─────────────────────────────────────────────────────────────┐
│  Step 3: 提示词优化 (generate_prompts.py)                     │
│  输入: 分镜JSON                                               │
│  输出: 可复制的即梦AI指令                                      │
│  * 画面描述 + 运镜指令 + 负面提示词                              │
│  * 素材@引用语法                                              │
└─────────────────────────────────────────────────────────────┘
                              ↓
┌─────────────────────────────────────────────────────────────┐
│  Step 4: 批量生成 (batch_generate.py)                         │
│  输入: 提示词JSON                                             │
│  输出: 素材文件 + 生成报告                                     │
│  * 并行生成                                                   │
│  * 进度跟踪                                                   │
│  * 断点续传                                                   │
└─────────────────────────────────────────────────────────────┘
                              ↓
┌─────────────────────────────────────────────────────────────┐
│  Step 5: 视频合成 (synthesize_video.py)                      │
│  输入: 生成报告                                                │
│  输出: 最终成片MP4                                             │
│  * 自动拼接                                                   │
│  * 转场效果                                                   │
│  * 字幕压制                                                   │
└─────────────────────────────────────────────────────────────┘
```

## 使用示例

### 示例1：古风穿越甜宠

```
用户：帮我做穿越甜宠漫剧，抖音竖屏

执行：
python scripts/generate_script.py \
  --idea "现代女孩意外穿越成为古代王妃，与冷面王爷先婚后爱" \
  --genre "古风" \
  --theme "甜宠" \
  --episodes 1 \
  --aspect "douyin" \
  --output "script.json"
```

**输出**：完整的古风穿越甜宠剧本，含角色设定、场景对白

### 示例2：悬疑推理

```
用户：做悬疑探案漫剧，B站横屏，2集

执行：
python scripts/generate_script.py \
  --idea "天才侦探破解连环密室杀人案" \
  --genre "悬疑" \
  --episodes 2 \
  --aspect "bilibili" \
  --output "script.json"
```

### 示例3：断点续传

```bash
# 首次执行
python scripts/batch_generate.py --prompts "prompts.json" --parallel 3

# 中断后恢复
python scripts/batch_generate.py --prompts "prompts.json" --parallel 3 --resume
```

## 最佳实践

### 1. 剧本优化

- 提供具体的人物关系和冲突点
- 明确故事的情感基调
- 说明目标受众

### 2. 分镜优化

- 保持镜头数量适中（每集20-24个）
- 注意场景切换的逻辑性
- 统一画幅比例

### 3. 提示词优化

- 参考即梦AI的生成效果调整描述词
- 负面提示词避免风格冲突
- 善用素材@引用保持角色一致性

### 4. 生成优化

- 并行数根据API限制调整
- 重要镜头单独生成优化
- 保留生成记录便于复盘

## 常见问题

### Q: 生成剧本太长/太短？

A: 使用 `--duration` 参数调整每集时长，默认1分钟约需20-24个镜头

### Q: 画幅不统一？

A: 所有脚本统一使用 `--aspect` 参数指定画幅，建议在剧本阶段就确定

### Q: 批量生成中断？

A: 使用 `--resume` 参数自动续传，检查点保存在 `batch_checkpoint.json`

### Q: 如何保持角色一致性？

A: 使用 `--reference_images` 参数传入角色立绘，或在提示词中使用 @角色名 引用

## 更新日志

### v1.0.0 (2024-05)

- 全新发布
- 支持一键生成完整剧本
- 支持完整分镜（非关键镜头）
- 支持多平台画幅统一
- 支持断点续传和进度跟踪
- 统一JSON Schema v1.0

## 贡献指南

欢迎提交Issue和Pull Request！

## 许可证

MIT License

## 联系方式

- 项目主页：[GitHub Repository]
- 问题反馈：[Issue Tracker]
