# 环境初始化说明

本文档详细说明PPT视频生成器的环境初始化步骤。

---

## 环境目录结构

初始化后创建的目录结构：

```
ppt-video-env/
├── services/              # 服务脚本
│   ├── template_service.py
│   ├── screenshot_service.py
│   ├── tts_service.py
│   ├── video_service.py
│   ├── subtitle_service.py
│   └── poster_service.py
├── content/               # 内容文件目录
├── output/                # 输出目录
├── main.py                # 主入口脚本
├── config.py              # 配置文件
├── estimate_duration.py   # 时长估算脚本
└── pyproject.toml         # Python依赖
```

---

## 重要规则

- 服务脚本目录名是 services，Python导入使用 from services.xxx import XxxService
- **所有Python命令必须使用 uv run**，例如：uv run python main.py
- 不要直接运行 python xxx.py，会因缺少依赖而失败

---

## 初始化步骤

### 运行环境初始化脚本

```powershell
# 在任意目录运行
powershell -ExecutionPolicy Bypass -File <技能目录>/project_template/setup_env.ps1
```

脚本会自动：
- 检测 ppt-video-env 目录是否存在 → 存在则跳过
- 不存在则创建目录、复制文件、运行 uv sync
- 检测 Playwright Chromium 浏览器 → 不存在则提示安装

---

## 首次运行

如果脚本提示浏览器未安装：

```powershell
cd ppt-video-env
uv run playwright install chromium
```

**注意**：Playwright浏览器只需安装一次，多个视频共享。

---

## 系统要求

| 要求 | 版本 | 说明 |
|------|------|------|
| Python | 3.13.11 | 通过uv管理 |
| Playwright | 1.50.0 | 匹配chromium-1200 |
| Chromium | 1200 | Chrome 143 |
| FFmpeg | 最新版 | 用于视频合成 |