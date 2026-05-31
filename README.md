# PPT 视频生成器

从结构化 PPT 内容生成完整的教程视频，包含配音、字幕和封面图片。

## 功能特点

- **一键生成**：从内容文件自动生成完整视频流程
- **多种布局**：支持 17 种幻灯片布局模板
- **语音合成**：使用 Edge TTS 生成自然流畅的中文配音
- **字幕同步**：自动生成与音频同步的 SRT 字幕
- **封面生成**：自动生成视频封面海报
- **时长控制**：支持调整 TTS 速率控制视频时长

## 系统要求

| 依赖 | 版本 | 说明 |
|------|------|------|
| Python | 3.13.11 | 通过 uv 管理 |
| Playwright | 1.50.0 | 匹配 chromium-1200 |
| Chromium | 1200 | Chrome 143 |
| FFmpeg | 最新版 | 用于视频合成 |

## 快速开始

### 1. 环境初始化

```powershell
# 运行环境初始化脚本
powershell -ExecutionPolicy Bypass -File project_template/setup_env.ps1
```

脚本会自动：
- 检测 `ppt-video-env` 目录是否存在
- 创建环境并安装依赖
- 检测 Playwright Chromium 浏览器

首次运行如提示浏览器未安装：

```powershell
cd ppt-video-env
uv run playwright install chromium
```

### 2. 创建内容文件

参考 `examples/slides_data_example.py` 创建内容文件：

```python
slides_data = [
    {
        "id": "slide-001",
        "layout": "cover",  # 布局类型
        "content": {
            "title": "视频标题",
            "subtitle": "副标题",
            "author": "作者",
            "organization": "单位"
        },
        "script": "这是配音解说文字..."
    },
    # 更多幻灯片...
]

# 封面海报数据（必填）
POSTER_DATA = {
    "title": "视频标题",
    "subtitle": "副标题",
    "description": "视频简介",
    "author": "作者",
    "organization": "单位",
    "tags": ["标签1", "标签2"],
    "duration": "约10分钟",
    "audience": "目标受众"
}
```

### 3. 生成视频

```bash
cd ppt-video-env
uv run python main.py --content content/<主题>_slides.py --output output/<主题> --clean
```

**参数说明**：
- `--content`：内容文件路径（必填）
- `--output`：输出目录（默认 output）
- `--clean`：清理输出目录后重新生成

## 输出文件

| 文件 | 描述 |
|------|------|
| `output/<主题>/video/final.mp4` | 最终视频（1280x720） |
| `output/<主题>/video/subtitles.srt` | SRT 字幕文件 |
| `output/<主题>/poster/poster.png` | 封面图片 |
| `output/<主题>/description.txt` | 视频简介 |

## 可用布局类型

| 布局 | 说明 |
|------|------|
| `cover` | 封面页（包含作者信息） |
| `hero` | 大标题页面（描述和要点列表） |
| `cards` | 功能卡片网格（3-6 个卡片） |
| `comparison` | 左右对比（错误 vs 正确） |
| `callout` | 引用/提示框（带示例） |
| `flowchart` | 流程步骤（3 步） |
| `table` | 数据表格 |
| `before_after` | 前后对比 |
| `feature_highlight` | 功能亮点（3 步） |
| `formula` | 公式展示（带元素） |
| `tip_box` | 提示框（带优势列表） |
| `checklist` | 检查清单（3 列） |
| `pros_cons` | 优缺点对比 |
| `quick_tips` | 快捷技巧网格 |
| `case_study` | 案例研究（带对话） |
| `summary_cards` | 总结要点（5 列） |
| `cta` | 结尾行动号召 |

## 时长控制

视频时长由解说文字长度决定（中文约每秒 4.5 字）。

如需调整时长，在 `config.py` 中修改 TTS 速率：

```python
TTS_RATE = "+0%"   # 正常速度
TTS_RATE = "+15%"  # 加速 15%（缩短时长约 13%）
```

**估算时长**：

```bash
cd ppt-video-env
uv run python estimate_duration.py content/<主题>_slides.py
uv run python estimate_duration.py content/<主题>_slides.py --rate +15%
```

## 项目结构

```
ppt-video-generator/
├── SKILL.md                    # Skill 定义文件
├── README.md                   # 本文件
├── project_template/           # 环境模板
│   ├── main.py                 # 主入口脚本
│   ├── config.py               # 配置文件
│   ├── pyproject.toml          # uv 依赖配置
│   ├── setup_env.ps1           # 环境初始化脚本
│   └── estimate_duration.py    # 时长估算脚本
├── scripts/                    # 服务脚本
│   ├── template_service.py     # HTML 模板渲染
│   ├── screenshot_service.py   # Playwright 截图
│   ├── tts_service.py          # Edge TTS 语音合成
│   ├── subtitle_service.py     # 字幕生成
│   ├── video_service.py        # FFmpeg 视频合成
│   └── poster_service.py       # 封面海报生成
├── references/                  # 参考文档
│   ├── environment_setup.md    # 环境初始化说明
│   ├── project_structure.md    # 项目结构说明
│   ├── content_generator.md    # 内容生成指南
│   └── quality_checker.md      # 质量检查指南
└── examples/                   # 示例文件
    └── slides_data_example.py  # 完整内容示例
```

## 使用技巧

1. **内容为王**：重点在于创建高质量的 `slides_data.py`
2. **自然表达**：解说文字应自然流畅，避免过于正式
3. **布局匹配**：根据内容类型选择合适的布局
4. **时长估算**：中文约每秒 4.5 字（Edge TTS 实测）
5. **增量生成**：再次生成视频时无需重新初始化环境

## 作为 Claude Code Skill 使用

本项目可注册为 Claude Code Skill，在对话中触发：

```
用户：帮我创建一个关于 Python 基础的教程视频
Claude：[触发 ppt-video-generator skill，引导用户完成视频生成]
```

## 许可证

MIT License