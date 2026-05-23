---
name: ai-comic-drama-producer
description: 一句话生成AI漫剧：剧本+完整分镜+即梦AI提示词+批量生成+视频合成；当需要AI漫剧制作或一键生成漫剧时使用
dependency:
  python:
    - json
    - argparse
    - subprocess
---

# AI漫剧制作专家 v3.0

> 全自动一键生成 + 半自动分步执行 | 专属工具：即梦AI + Python自动化脚本

## 核心能力

本技能支持两种工作模式：

| 模式 | 输入 | 执行方式 | 适用场景 |
|------|------|----------|----------|
| **一键生成** | 一句话想法 | 全自动执行 | 快速出片、批量生产 |
| **分步执行** | 分步指令 | 半自动+人工确认 | 精细调整、品质优先 |

---

## 一键生成工作流（极速流）

### 画幅/平台选择

| 参数值 | 平台 | 分辨率 | 宽高比 |
|--------|------|--------|--------|
| `douyin` | 抖音/快手竖屏 | 1080x1920 | 9:16 |
| `bilibili` | B站横屏 | 1920x1080 | 16:9 |
| `xiaohongshu` | 小红书竖屏 | 1080x1920 | 9:16 |
| `youtube` | YouTube横屏 | 1920x1080 | 16:9 |
| `9_16` | 竖屏通用 | 1080x1920 | 9:16 |
| `16_9` | 横屏通用 | 1920x1080 | 16:9 |
| `1_1` | 方形 | 1080x1080 | 1:1 |

### 执行命令

```bash
# 步骤1：生成剧本（支持指定画幅）
python scripts/generate_script.py \
  --idea "你的故事想法" \
  --genre "类型" \
  --episodes 3 \
  --duration 2 \
  --style "国漫写实" \
  --aspect "douyin" \
  --output "script_output.json"

# 步骤2：生成分镜（统一画幅）
python scripts/generate_storyboard.py \
  --script "script_output.json" \
  --aspect "douyin" \
  --output "storyboard_output.json"

# 步骤3：生成即梦AI提示词（统一画幅）
python scripts/generate_prompts.py \
  --storyboard "storyboard_output.json" \
  --aspect "douyin" \
  --output "prompts_output.json"

# 步骤4：批量生成视频（调用即梦AI）
python scripts/batch_generate.py \
  --prompts "prompts_output.json" \
  --parallel 3 \
  --output "batch_report.json"

# 步骤5：合成最终成片
python scripts/synthesize_video.py \
  --clips "clips.json" \
  --output "output/final_video.mp4" \
  --platform "douyin"
```

### 输入示例

```
用户输入："帮我做一个穿越甜宠漫剧"（抖音竖屏）

一键执行：
python scripts/generate_script.py \
  --idea "现代女孩意外穿越成为古代王妃，与冷面王爷从相互讨厌到相爱" \
  --genre "甜宠" \
  --episodes 5 \
  --style "古风" \
  --aspect "douyin"
```

### 输出成果

- 完整剧本（含多集分场景分镜，每场景3-4个完整镜头）
- 专业分镜脚本（含景别/运镜/时长，统一画幅）
- 即梦AI可执行提示词（全部镜头，统一9:16竖屏）
- 批量生成任务清单
- 最终成片视频

---

## 引导模式标准交互流程（推荐）

当用户表达漫剧制作意图时，按以下流程引导：

### 第一步：识别意图与收集信息

```
用户: "帮我做一个穿越甜宠漫剧"

智能体:
━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━
请告诉我以下信息（可一次性提供或逐项回答）：

1️⃣ 目标平台？（抖音/B站/小红书/YouTube）
2️⃣ 集数？（默认3集）
3️⃣ 每集时长？（默认1分钟）
4️⃣ 视觉风格？（国漫写实/日系二次元/韩漫画风）
5️⃣ 是否有角色素材？（有/无）

或者直接告诉我："帮我做X集X分钟的X平台X风格漫剧"
━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━
```

### 第二步：确认参数后生成剧本

```
用户: "抖音，5集，每集1分钟，国漫写实风格"

智能体:
━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━
好的！开始生成漫剧...

📝 正在生成剧本（5集，抖音竖屏9:16）...
━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━

生成完成！

【第一集剧本预览】
━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━
🎬 第一集：命运交织

📍 场景1：现代都市·办公室
   时间：清晨 | 天气：晴朗
   镜头1：远景 - 都市高楼林立，日出时分
   镜头2：全景 - 女主角走入写字楼大厅
   镜头3：中景 - 女主角坐在工位上，表情疲惫
   ...

📍 场景2：古代王府·庭院
   时间：傍晚 | 天气：多云
   镜头1：全景 - 王府庭院，花瓣飘落
   镜头2：中景 - 男主角独坐石凳，若有所思
   ...

【共7个场景，24个完整镜头】

是否需要修改剧本？（是/否）
━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━
```

### 第三步：确认分镜

```
用户: "可以"

智能体:
━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━
正在生成完整分镜脚本（24个镜头，统一9:16画幅）...
━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━

【分镜预览】
━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━
S01-001 | 远景 | 固定 | 6秒
   即梦提示词: 都市高楼林立，日出时分，远景，9:16画幅，1080x1920...
   
S01-002 | 全景 | 固定 | 6秒
   即梦提示词: 现代女性走入高档写字楼大厅...
   
...

【完整24个镜头的分镜脚本已生成】

是否继续生成即梦AI提示词？（是/否）
━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━
```

### 第四步：确认提示词

```
用户: "是"

智能体:
━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━
正在生成即梦AI提示词（24个镜头）...
━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━

【提示词预览（前3个）】
━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━
🎬 S01-001 - 可直接复制到即梦AI：
   都市高楼林立，日出时分，远景，固定镜头
   晴朗，9:16竖屏画幅，1080x1920，电影感，高质量

🎬 S01-002 - 可直接复制到即梦AI：
   现代女性走入高档写字楼大厅，全景，固定镜头
   清晨，9:16竖屏画幅，1080x1920，电影感，高质量

...

【共24个提示词】

是否开始批量生成视频？（是/否）
━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━
```

### 第五步：批量生成

```
用户: "是"

智能体:
━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━
开始批量生成视频...
━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━

进度: [████████████████████░░░░░] 20/24 (83.3%)
正在生成: S01-004.mp4 | 速度: 0.8/s | 剩余: 8s

...
━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━

批量生成完成！
- 成功: 22个
- 失败: 2个（已自动重试）
- 成功率: 91.7%

是否开始合成最终成片？（是/否）
━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━
```

### 第六步：合成成片

```
用户: "是"

智能体:
━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━
正在合成最终成片...
━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━

✅ 合成完成！

📹 最终成片: output/final_comic_drama.mp4
⏱️ 时长: 2分30秒
📐 分辨率: 1080x1920 (9:16竖屏)
📦 文件大小: 45MB

🎉 恭喜！你的漫剧已完成！
━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━
```

---

## 分步执行工作流（精品流）

### 阶段1：项目立项与需求分析

收集以下信息：

| 信息项 | 可选值 |
|--------|--------|
| 漫剧类型 | 都市/玄幻/校园/古风/科幻/甜宠/悬疑/逆袭/武侠 |
| 工作流选择 | 极速流（一键生成）/ 精品流（分步执行） |
| 目标受众 | 年龄、性别、兴趣偏好 |
| 单集时长 | 1-3分钟 |
| 总集数 | 12-24集 |
| 核心主题 | 用户自由描述 |
| 风格偏好 | 日系二次元/国漫写实/美式卡通/水墨风/韩漫画风/仿真人 |
| 发布平台 | 抖音/快手/B站/小红书/腾讯视频/YouTube |

### 阶段2：剧本创作

使用脚本生成剧本：

```bash
python scripts/generate_script.py \
  --idea "你的故事想法" \
  --genre "类型" \
  --episodes 3 \
  --duration 2 \
  --style "风格" \
  --aspect "douyin" \
  --output "script.json"
```

### 阶段3：分镜设计（完整分镜头）

每个场景生成完整的3-4个分镜头，不再只生成关键镜头：

```bash
python scripts/generate_storyboard.py \
  --script "script.json" \
  --aspect "douyin" \
  --template "standard" \
  --output "storyboard.json"
```

### 阶段4：即梦AI素材生成（统一画幅）

```bash
# 生成提示词（统一画幅参数）
python scripts/generate_prompts.py \
  --storyboard "storyboard.json" \
  --characters "assets_index.json" \
  --aspect "douyin" \
  --output "prompts.json"

# 批量生成视频
python scripts/batch_generate.py \
  --prompts "prompts.json" \
  --parallel 3 \
  --output "report.json"
```

### 阶段5：后期合成

```bash
python scripts/synthesize_video.py \
  --clips "clips.json" \
  --audio "audio.json" \
  --subtitle "subtitle.srt" \
  --output "final.mp4" \
  --platform "douyin"
```

---

## 即梦AI能力速查

### 模型选择

| 模型 | 适用场景 |
|------|---------|
| 图4.5 | 人像场景首选 |
| 图4.1 | 海报编辑、影视分镜 |
| Seedance 2.0 | 视频生成、多模态参考 |
| 视频3.5 Pro | 视频+音频同步生成 |

### @素材引用语法

```
@图片1 的人物作为主体
@图片2 的背景
@视频1 的运镜方式
@音频1 的语音驱动口型
```

### 运镜关键词

| 运镜 | 关键词 |
|------|--------|
| 推镜头 | push in, zoom in |
| 拉镜头 | pull out, zoom out |
| 环绕 | orbit shot, arc shot |
| 手持晃动 | handheld, shaky cam |

### 分时段提示词（10秒+镜头）

```
0-4秒：远景，城市全景，缓慢推镜头
4-8秒：中景，人物从远处走来，跟镜头
8-12秒：特写，人物驻足转身，逆光
```

---

## 素材管理

### 素材目录结构

```
materials/
├── characters/     # 角色素材（3-5张/角色）
├── scenes/         # 场景素材
├── props/          # 道具素材
└── styles/         # 风格参考
```

### 扫描素材

```bash
python scripts/manage_assets.py \
  --upload_dir "./materials" \
  --output "assets_index.json"
```

---

## 平台发布参数

| 平台 | 分辨率 | 宽高比 | 码率 |
|------|--------|--------|------|
| 抖音/快手 | 1080x1920 | 9:16 | 2M |
| B站 | 1920x1080 | 16:9 | 4M |
| YouTube | 1920x1080 | 16:9 | 8M |

---

## 资源索引

### 脚本

| 脚本 | 用途 | 调用方式 |
|------|------|----------|
| [scripts/generate_script.py](scripts/generate_script.py) | 一句话→完整剧本 | `python scripts/generate_script.py --idea "..."` |
| [scripts/generate_storyboard.py](scripts/generate_storyboard.py) | 剧本→分镜脚本 | `python scripts/generate_storyboard.py --script ...` |
| [scripts/generate_prompts.py](scripts/generate_prompts.py) | 分镜→即梦AI提示词 | `python scripts/generate_prompts.py --storyboard ...` |
| [scripts/manage_assets.py](scripts/manage_assets.py) | 素材资产管理 | `python scripts/manage_assets.py --upload_dir ...` |
| [scripts/synthesize_video.py](scripts/synthesize_video.py) | 视频合成 | `python scripts/synthesize_video.py --clips ...` |
| [scripts/batch_generate.py](scripts/batch_generate.py) | 批量生成调度 | `python scripts/batch_generate.py --prompts ...` |

### 参考文档

| 文档 | 内容 | 何时读取 |
|------|------|----------|
| [README.md](README.md) | 项目完整说明 | 首次使用/全局了解 |
| [references/json-schema.md](references/json-schema.md) | JSON数据交换规范 | 脚本间接口设计 |
| [references/script-guide.md](references/script-guide.md) | 脚本使用手册 | 详细参数说明 |
| [references/prompt-templates.md](references/prompt-templates.md) | 提示词模板库 | 快速生成提示词 |
| [references/asset-management.md](references/asset-management.md) | 素材管理规范 | 素材组织管理 |

---

## 负面提示词

```
模糊, 变形, 扭曲, 多手, 多脚, 多余肢体, 丑陋,
低分辨率, 水印, 文字, 噪点, 塑料质感, 过度光滑皮肤,
不自然表情, 不自然动作, 多余物体, 卡通风格, 动画风格
```

---

## 注意事项

1. **脚本依赖**：确保Python 3.8+，synthesize_video.py需要FFmpeg
2. **素材准备**：批量生成前建议先准备角色素材
3. **质量把控**：批量生成后检查失败任务，必要时重新生成
4. **平台适配**：发布前根据目标平台调整参数
