# 项目结构和输出文件说明

本文档说明PPT视频生成器的项目结构和输出文件。

---

## 输出文件

| 文件 | 描述 |
|------|------|
| output/<主题>/video/final.mp4 | 最终视频（1280x720） |
| output/<主题>/video/subtitles.srt | SRT字幕文件 |
| output/<主题>/poster/poster.png | 封面图片 |
| output/<主题>/description.txt | 视频简介 |

---

## 时长控制

如果视频超过时长限制，在 config.py 中调整TTS速率：

- TTS_RATE = "+0%" → 正常速度
- TTS_RATE = "+15%" → 加速15%（推荐用于10分钟限制）

字幕自动同步，因为它们使用实际音频时长。

---

## 打包资源文件

| 文件 | 功能 |
|------|------|
| scripts/template_service.py | HTML模板渲染（1440行，包含所有布局） |
| scripts/screenshot_service.py | Playwright截图捕获 |
| scripts/tts_service.py | Edge TTS语音合成（中文语音） |
| scripts/subtitle_service.py | 从音频时长生成SRT字幕 |
| scripts/video_service.py | FFmpeg视频合成 |
| scripts/poster_service.py | 封面海报生成 |
| project_template/config.py | 项目配置 |
| project_template/main.py | 主入口脚本 |
| project_template/setup_env.ps1 | 环境初始化脚本（PowerShell） |
| project_template/pyproject.toml | uv依赖配置 |
| project_template/estimate_duration.py | 时长估算脚本 |
| examples/slides_data_example.py | 内容示例 |

---

## 可用布局类型

| 布局 | 说明 |
|------|------|
| cover | 封面页（包含作者信息） |
| hero | 大标题页面（描述和要点列表） |
| cards | 功能卡片网格（3-6个卡片） |
| comparison | 左右对比（错误vs正确） |
| callout | 引用/提示框（带示例） |
| flowchart | 流程步骤（3步） |
| table | 数据表格 |
| before_after | 前后对比 |
| feature_highlight | 功能亮点（3步） |
| formula | 公式展示（带元素） |
| tip_box | 提示框（带优势列表） |
| checklist | 检查清单（3列） |
| pros_cons | 优缺点对比 |
| quick_tips | 快捷技巧网格 |
| case_study | 案例研究（带对话） |
| summary_cards | 总结要点（5列） |
| cta | 结尾行动号召 |