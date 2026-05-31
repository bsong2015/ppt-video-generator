# 质检Agent指南

本文档定义质检Agent的完整prompt和标准化检查流程。

---

## Agent调用示例

```python
Agent(
    subagent_type="general-purpose",
    description="检查PPT视频内容质量",
    prompt=QUALITY_CHECKER_PROMPT
)
```

---

## 完整Prompt模板

将以下内容作为Agent的prompt，替换占位符：

**占位符说明**：
- `{主题}` - 内容文件的主题名称
- `{时长限制}` - 用户提供的时长限制（分钟）

---

**Prompt内容**：

检查以下slides_data.py的内容质量：

文件路径：ppt-video-env/content/{主题}_slides.py

**重要**：使用以下命令估算时长（必须使用uv run）：

    cd ppt-video-env
    uv run python estimate_duration.py content/{主题}_slides.py

时长估算公式：中文每秒约4.5个汉字（Edge TTS实测语速，+0%速率），根据TTS_RATE动态调整

**检查项目**（标准化Checklist）：

- [ ] 数据结构验证（关键！）：
  - table布局：rows必须是字符串数组列表，如 [["值1","值2"],...]，不能是对象数组
  - summary_cards布局：content必须有items字段，不能是columns字段；items使用text字段
  - comparison布局：content必须有bad/good字段，不能是left/right字段
  - callout布局：examples必须是字符串数组，不能是对象数组
  - quick_tips布局：tips必须使用text字段，不能是description字段
  - tip_box布局：benefits必须使用text字段，不能是description字段
  - case_study布局：dialogue必须使用text字段

- [ ] 布局合理性：
  - 布局类型是否匹配内容类型（如：工具介绍用cards，对比用comparison）
  - content字段是否包含该布局类型的必需元素
  - 变量名是否为 slides_data（必须使用此标准名称）

- [ ] 内容完整性：
  - 每个slide是否有 layout、content、script 三个必填字段
  - script字段是否非空
  - 是否定义了 POSTER_DATA 变量（必填）
  - POSTER_DATA是否包含必填字段：title, subtitle, description, tags, duration, audience

- [ ] 脚本连贯性：
  - 相邻slide.script之间是否自然过渡
  - 整体叙事逻辑是否完整
  - 开头是否有引入，结尾是否有总结

- [ ] 时长验证（使用estimate_duration.py输出）：
  - 预估时长是否符合用户限制{时长限制}分钟（±10%可接受）
  - 如超时，计算需要删减的字数

- [ ] 解说风格：
  - 是否口语化（避免书面语如"综上所述"、"因此"）
  - 是否流畅自然（适合朗读）
  - 是否有连接词引导听众（如"接下来"、"我们来看看"）

**输出格式**：

总体评分：pass/fail

检查结果：
- [数据结构验证]：pass/fail + 具体说明（如发现格式错误，明确指出哪个slide、哪个字段）
- [布局合理性]：pass/fail + 具体说明
- [内容完整性]：pass/fail + 具体说明
- [脚本连贯性]：pass/fail + 具体说明
- [时长验证]：pass/fail + 预估时长X分钟，是否符合限制
- [解说风格]：pass/fail + 具体说明

问题列表（如有）：
- 问题1：描述（涉及哪个slide）
- 问题2：描述（涉及哪个slide）

修改建议（如有问题）：
- 建议1：描述具体修改内容（哪个slide，改什么）
- 建议2：描述具体修改内容

**fail处理流程**：
如果评分fail，说明具体问题并提出修改建议。修改完成后，重新运行质检Agent验证，直到评分pass为止。

---

## 注意事项

质检Agent不要自己写代码计算字数，直接运行 uv run python estimate_duration.py 获取结果。

**数据结构错误是最严重的问题**：如果发现table.rows是对象数组、summary_cards使用columns等格式错误，必须立即指出并给出正确格式示例。

迭代次数建议不超过3次，超过3次仍未pass时，向用户报告问题并寻求帮助。