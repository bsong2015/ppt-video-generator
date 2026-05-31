---
name: ppt-video-generator
description: 从结构化PPT内容生成教程视频。当用户想要创建教育/教学视频、教程视频、演示视频，或从幻灯片/PPT内容生成视频时，使用此技能。触发短语包括"创建视频"、"生成教程视频"、"制作PPT视频"、"将幻灯片转换为视频"、"制作视频"、"生成教程视频"或任何涉及幻灯片或教育内容的视频创建请求。
---

# PPT视频生成器

从结构化内容生成完整的教程视频，包含配音、字幕和封面图片。

## 核心优势

- **单一Python环境**：一次初始化，多次使用
- **自动环境检测**：存在则跳过，不存在才创建
- **固定Playwright版本**：匹配已有浏览器，无需下载

---

## 用户输入参数

使用AskUserQuestion工具询问用户以下参数（注意：每个问题至少2个选项）：

| 参数 | 描述 | 是否必填 |
|------|------|----------|
| topic | 视频主题/标题 | 必填 |
| pages | PPT页数 | 不必填（默认8-10页） |
| duration_limit | 最大时长（分钟） | 不必填 |
| author | 作者姓名 | 不必填 |
| organization | 单位名称 | 不必填 |

根据用户回答确定：
- 视频主题（用于标题和内容方向）
- 页数（用于规划内容结构）
- 时长限制（用于控制解说文字长度）
- 作者/单位（用于封面信息，用户输入才有）

---

## 工作流程

### 第0步：收集用户需求

使用AskUserQuestion工具获取以上参数。

### 第1步：环境初始化

详见 [环境初始化说明](references/environment_setup.md)

### 第2步：创建内容文件（双Agent架构）

#### 2.1 内容生成Agent

详见 [内容生成Agent指南](references/content_generator.md)

根据用户参数生成slides_data.py文件。

#### 2.2 质量检查Agent

详见 [质检Agent指南](references/quality_checker.md)

使用estimate_duration.py验证时长，检查内容质量。

#### 2.3 根据质检结果调整

如果质检评分fail：
1. 根据修改建议调整slides_data.py
2. 再次运行质检Agent验证
3. 直到评分pass为止（建议不超过3次迭代）

### 第3步：生成视频

```bash
cd ppt-video-env
uv run python main.py --content content/<主题>_slides.py --output output/<主题> --clean
```

参数说明：
- --content: 内容文件路径（必填）
- --output: 输出目录（默认output）
- --clean: 清理输出目录后重新生成

### 第4步：生成视频简介

编写简洁的简介（不超过100字），包含：
- 视频教学内容
- 涵盖的主要话题
- 目标受众
- 视频时长

保存到 output/<主题>/description.txt

---

## 项目结构和输出文件

详见 [项目结构说明](references/project_structure.md)

---

## 技巧提示

1. 内容生成是主要任务 - 重点在于创建好的slides_data.py
2. 解说文字应自然流畅，不要过于正式
3. 不同内容类型使用合适的布局
4. 时长由解说文字长度决定（中文约每秒4.5字，Edge TTS实测）
5. 使用--clean参数从零重新生成
6. 再次生成视频时无需重新初始化环境