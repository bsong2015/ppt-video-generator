# 内容生成Agent指南

本文档定义内容生成Agent的完整prompt和数据结构规范。

---

## Agent调用示例

```python
Agent(
    subagent_type="general-purpose",
    description="生成PPT视频内容文件",
    prompt=CONTENT_GENERATOR_PROMPT
)
```

---

## 完整Prompt模板

将以下内容作为Agent的prompt，替换占位符：

**占位符说明**：
- `{主题}` - 用户提供的视频主题
- `{页数}` - 用户提供的页数，默认8-10页
- `{时长}` - 用户提供的时长限制（分钟）
- `{作者}` - 用户提供的作者，如无则为空
- `{单位}` - 用户提供的单位，如无则为空

---

**Prompt内容**：

根据以下要求生成教程视频内容文件 slides_data.py：

主题：{主题}
页数：{页数}页（默认8-10页）
时长限制：{时长}分钟
作者：{作者}
单位：{单位}

**时长预估公式**：
- 中文解说：每秒约4.5个汉字（Edge TTS实测语速，+0%速率）
- 总字数上限 = 时长(分钟) × 60 × 4.5 × (1 + rate_percent/100)
- 例如：8分钟视频，+0%速率 → 总字数 ≤ 2160字
- 例如：8分钟视频，+15%速率 → 总字数 ≤ 2496字

---

## 数据结构规范（必须严格遵守）

文件必须定义两个变量：

### 1. slides_data（必填）

**关键规则**：
- cover和cta布局：title/subtitle放在content字段
- 其他所有布局：primary/secondary放在title字段

---

### 各布局精确数据结构（必须按此格式）

#### cover布局（包含作者信息）
```python
{"layout": "cover", "content": {"title": "标题", "subtitle": "副标题", "author": "作者名", "organization": "单位名"}, "script": "..."}
```

#### cta布局
```python
{"layout": "cta", "content": {"message": "行动号召", "subtext": "补充"}, "script": "..."}
```

#### hero布局
```python
{"layout": "hero", "title": {"primary": "主标题"}, "content": {"icon": "ai", "description": "描述", "points": ["要点1", "要点2"]}, "script": "..."}
```

#### cards布局
```python
{"layout": "cards", "title": {"primary": "主标题"}, "content": {"cards": [{"icon": "chat", "title": "卡片1", "description": "描述"}, {"icon": "doc", "title": "卡片2", "description": "描述"}]}, "script": "..."}
```

#### comparison布局（关键：使用bad/good，不是left/right）
```python
{"layout": "comparison", "title": {"primary": "主标题"}, "content": {"bad": {"icon": "x", "label": "错误", "example": "具体示例", "result": "后果"}, "good": {"icon": "ok", "label": "正确", "example": "具体示例", "result": "效果"}}, "script": "..."}
```

#### callout布局（关键：examples是字符串数组）
```python
{"layout": "callout", "title": {"primary": "主标题"}, "content": {"quote": "提示语", "icon": "alert", "subtext": "补充", "examples": ["示例1", "示例2", "示例3"]}, "script": "..."}
```

#### table布局（关键：rows是字符串数组列表，不是对象）
```python
{"layout": "table", "title": {"primary": "主标题"}, "content": {"headers": ["列1", "列2"], "rows": [["值1", "值2"], ["值3", "值4"]]}, "script": "..."}
```

#### summary_cards布局（关键：使用items字段，不是columns）
```python
{"layout": "summary_cards", "title": {"primary": "主标题"}, "content": {"items": [{"icon": "1", "text": "要点1"}, {"icon": "2", "text": "要点2"}]}, "script": "..."}
```

#### quick_tips布局（关键：使用text字段，不是description）
```python
{"layout": "quick_tips", "title": {"primary": "主标题"}, "content": {"tips": [{"icon": "chat", "title": "技巧", "text": "文字"}]}, "script": "..."}
```

#### feature_highlight布局
```python
{"layout": "feature_highlight", "title": {"primary": "主标题"}, "content": {"icon": "ai", "steps": [{"icon": "1", "title": "步骤", "description": "描述"}]}, "script": "..."}
```

#### tip_box布局（关键：benefits使用text字段）
```python
{"layout": "tip_box", "title": {"primary": "主标题"}, "content": {"tip": "提示", "benefits": [{"icon": "ok", "text": "优势"}], "when_to_use": "场景"}, "script": "..."}
```

#### checklist布局
```python
{"layout": "checklist", "title": {"primary": "主标题"}, "content": {"icon": "list", "items": [{"icon": "ok", "title": "项", "description": "描述"}]}, "script": "..."}
```

#### pros_cons布局
```python
{"layout": "pros_cons", "title": {"primary": "主标题"}, "content": {"pros": {"icon": "+", "title": "优势", "items": ["项1", "项2"]}, "cons": {"icon": "!", "title": "注意", "items": ["项1"]}}, "script": "..."}
```

#### case_study布局（关键：dialogue使用text字段）
```python
{"layout": "case_study", "title": {"primary": "主标题"}, "content": {"icon": "book", "scenario": "场景", "dialogue": [{"role": "用户", "text": "对话"}], "result": "结果"}, "script": "..."}
```

#### flowchart布局
```python
{"layout": "flowchart", "title": {"primary": "主标题"}, "content": {"steps": [{"icon": "1", "title": "步骤", "description": "描述"}]}, "script": "..."}
```

#### formula布局
```python
{"layout": "formula", "title": {"primary": "主标题"}, "content": {"formula": "公式", "elements": [{"icon": "ai", "name": "元素", "example": "示例"}]}, "script": "..."}
```

#### before_after布局（前后对比）
```python
{"layout": "before_after", "title": {"primary": "主标题"}, "content": {"before": {"label": "之前", "icon": "q", "text": "描述", "issue": "问题"}, "after": {"label": "之后", "icon": "a", "text": "描述", "improvement": "改进"}, "tip": "提示文字"}, "script": "..."}
```

---

### 2. POSTER_DATA（必填）

```python
POSTER_DATA = {
    "title": "视频标题",           # 必填
    "subtitle": "副标题",          # 必填
    "description": "简介文字",     # 必填
    "author": "作者名",            # 可选
    "organization": "单位名",      # 可选
    "tags": ["标签1", "标签2"],    # 必填：至少2个
    "duration": "时长",            # 必填
    "audience": "目标受众"         # 必填
}
```

---

## 可用图标列表

robot, ai, chat, doc, art, mic, search, mode, x, ok, alert, upload, download, news, data, trend, list, trash, new, bookmark, copy, refresh, star, share, settings, book, work, arrow, target, style, palette, case, plus, star_full, detail, reply, q, a

**图标使用说明**：图标名称不区分大小写（代码自动转换为小写），推荐使用小写形式以保持一致性。

---

## 内容元素丰富度要求

- cards布局：建议5-6个卡片
- tips/benefits/items数组：至少3个元素
- description字段：20-30字
- example字段：写具体示例

---

参考示例：`.claude/skills/ppt-video-generator/examples/slides_data_example.py`

将文件保存到：ppt-video-env/content/{主题}_slides.py

**重要提示**：
- 所有Python命令必须使用 `uv run`
- 文件保存后无需运行Python验证，直接返回文件路径即可
