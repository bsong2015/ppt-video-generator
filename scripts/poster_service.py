# -*- coding: utf-8 -*-
"""
封面海报服务 - 生成宣传海报HTML并截图
自动检测系统中已安装的Chromium浏览器
"""
import os
from pathlib import Path
from typing import Dict, Any

from playwright.sync_api import sync_playwright


def find_chromium_path():
    """自动检测系统中已安装的Chromium路径"""
    playwright_path = Path(os.environ.get('LOCALAPPDATA', '')) / 'ms-playwright'
    if not playwright_path.exists():
        return None

    # 设置环境变量
    os.environ['PLAYWRIGHT_BROWSERS_PATH'] = str(playwright_path)

    # 找到chromium目录（排除chromium_headless_shell）
    chromium_dirs = [d for d in playwright_path.glob('chromium-*')
                     if 'headless' not in d.name]
    if not chromium_dirs:
        return None

    # 尝试找到有效的chrome.exe（支持chrome-win64和chrome-win两种目录名）
    for chromium_dir in chromium_dirs:
        for subdir in ['chrome-win64', 'chrome-win']:
            chrome_exe = chromium_dir / subdir / 'chrome.exe'
            if chrome_exe.exists():
                return str(chrome_exe)

    return None


class PosterService:
    """封面海报生成服务"""

    @staticmethod
    def generate_poster_html(data: Dict[str, Any], output_path: str) -> str:
        """
        生成封面海报HTML文件

        Args:
            data: 封面数据
                - title: 主标题
                - subtitle: 副标题
                - description: 简介
                - author: 作者
                - organization: 单位
                - tags: 标签列表
                - duration: 时长（分钟）
                - audience: 目标受众
            output_path: HTML输出路径

        Returns:
            HTML文件路径
        """
        output_path = Path(output_path)
        output_path.parent.mkdir(parents=True, exist_ok=True)

        title = data.get("title", "教程标题")
        subtitle = data.get("subtitle", "")
        description = data.get("description", "")
        author = data.get("author", "")
        organization = data.get("organization", "")
        tags = data.get("tags", [])
        duration = data.get("duration", "")
        audience = data.get("audience", "")

        # 生成标签HTML
        tags_html = ""
        for tag in tags:
            tags_html += f'<span class="tag">{tag}</span>\n'

        # 注意：CSS中的大括号需要双写 {{ }} 以在f-string中正确输出
        html_content = f"""<!DOCTYPE html>
<html lang="zh-CN">
<head>
    <meta charset="UTF-8">
    <title>{title} - 宣传海报</title>
    <style>
        * {{ margin: 0; padding: 0; box-sizing: border-box; }}
        body {{
            width: 1280px;
            height: 720px;
            overflow: hidden;
            font-family: 'Microsoft YaHei', 'PingFang SC', sans-serif;
        }}
        .poster {{
            width: 1280px;
            height: 720px;
            background: linear-gradient(135deg, #1a1a2e 0%, #16213e 50%, #0f3460 100%);
            position: relative;
            display: flex;
            flex-direction: column;
            align-items: center;
            justify-content: center;
        }}
        .bg-circle-1 {{
            position: absolute;
            width: 400px;
            height: 400px;
            border-radius: 50%;
            background: radial-gradient(circle, rgba(99, 102, 241, 0.3) 0%, transparent 70%);
            top: -100px;
            right: -100px;
        }}
        .bg-circle-2 {{
            position: absolute;
            width: 300px;
            height: 300px;
            border-radius: 50%;
            background: radial-gradient(circle, rgba(236, 72, 153, 0.2) 0%, transparent 70%);
            bottom: -50px;
            left: -50px;
        }}
        .bg-line {{
            position: absolute;
            width: 600px;
            height: 2px;
            background: linear-gradient(90deg, transparent, rgba(99, 102, 241, 0.5), transparent);
            transform: rotate(-30deg);
            top: 200px;
            left: -100px;
        }}
        .content {{
            text-align: center;
            z-index: 10;
            padding: 40px;
        }}
        .ai-badge {{
            display: inline-flex;
            align-items: center;
            justify-content: center;
            width: 80px;
            height: 80px;
            background: linear-gradient(135deg, #6366f1, #8b5cf6);
            border-radius: 20px;
            margin-bottom: 30px;
            box-shadow: 0 10px 40px rgba(99, 102, 241, 0.4);
        }}
        .ai-badge svg {{
            width: 50px;
            height: 50px;
            fill: white;
        }}
        .main-title {{
            font-size: 52px;
            font-weight: bold;
            color: white;
            margin-bottom: 16px;
            letter-spacing: 4px;
            text-shadow: 0 4px 20px rgba(0,0,0,0.3);
        }}
        .subtitle {{
            font-size: 28px;
            color: #a5b4fc;
            margin-bottom: 40px;
            letter-spacing: 2px;
        }}
        .intro {{
            font-size: 18px;
            color: rgba(255, 255, 255, 0.85);
            line-height: 1.8;
            max-width: 700px;
            margin-bottom: 50px;
            text-align: center;
            padding: 20px 30px;
            background: rgba(255, 255, 255, 0.1);
            border-radius: 12px;
            border: 1px solid rgba(255, 255, 255, 0.2);
        }}
        .author-section {{
            display: flex;
            flex-direction: column;
            align-items: center;
            gap: 8px;
        }}
        .author-name {{
            font-size: 24px;
            color: white;
            font-weight: 500;
        }}
        .author-unit {{
            font-size: 18px;
            color: rgba(255, 255, 255, 0.7);
        }}
        .divider {{
            width: 60px;
            height: 3px;
            background: linear-gradient(90deg, #6366f1, #ec4899);
            border-radius: 2px;
            margin: 15px 0;
        }}
        .tags {{
            display: flex;
            gap: 12px;
            margin-top: 30px;
            justify-content: center;
            width: 100%;
        }}
        .tag {{
            padding: 8px 16px;
            background: rgba(99, 102, 241, 0.2);
            border: 1px solid rgba(99, 102, 241, 0.4);
            border-radius: 20px;
            color: #a5b4fc;
            font-size: 14px;
        }}
    </style>
</head>
<body>
    <div class="poster">
        <div class="bg-circle-1"></div>
        <div class="bg-circle-2"></div>
        <div class="bg-line"></div>

        <div class="content">
            <div class="ai-badge">
                <svg viewBox="0 0 24 24" xmlns="http://www.w3.org/2000/svg">
                    <path d="M12 2C6.48 2 2 6.48 2 12s4.48 10 10 10 10-4.48 10-10S17.52 2 12 2zm-1 17.93c-3.95-.49-7-3.85-7-7.93 0-.62.08-1.21.21-1.79L9 15v1c0 1.1.9 2 2 2v1.93zm6.9-2.1c-.26-.81-1-1.39-1.9-1.39h-1v-3c0-.55-.45-1-1-1H8v-2h2c.55 0 1-.45 1-1V7h2c1.1 0 2-.9 2-2v-.41c2.93 1.19 5 4.06 5 7.41 0 2.08-.8 3.97-2.1 5.3z"/>
                </svg>
            </div>

            <h1 class="main-title">{title}</h1>
            {f'<p class="subtitle">{subtitle}</p>' if subtitle else ''}

            {f'''<div class="intro">
                {description}
                {f'<br><strong style="color: #a5b4fc;">时长约{duration}分钟，适合{audience}观看。</strong>' if duration and audience else ''}
            </div>''' if description else ''}

            {f'''<div class="author-section">
                <div class="divider"></div>
                <p class="author-name">主讲：{author}</p>
                {f'<p class="author-unit">{organization}</p>' if organization else ''}
            </div>''' if author else ''}

            {f'''<div class="tags">
                {tags_html}
            </div>''' if tags else ''}
        </div>
    </div>
</body>
</html>"""

        with open(output_path, 'w', encoding='utf-8') as f:
            f.write(html_content)

        return str(output_path)

    @staticmethod
    def capture_poster(html_path: str, output_path: str) -> str:
        """
        截取封面海报为PNG

        Args:
            html_path: HTML文件路径
            output_path: PNG输出路径

        Returns:
            PNG文件路径
        """
        chromium_path = find_chromium_path()

        # 转换为绝对路径（Playwright 的 file:// URL 需要完整路径）
        abs_html_path = Path(html_path).absolute()

        with sync_playwright() as p:
            if chromium_path:
                browser = p.chromium.launch(executable_path=chromium_path)
            else:
                browser = p.chromium.launch()  # fallback

            page = browser.new_page(viewport={"width": 1280, "height": 720})

            page.goto(f"file://{abs_html_path}", timeout=15000)
            page.wait_for_load_state("load", timeout=10000)

            page.screenshot(path=output_path, full_page=False)

            browser.close()

        print(f"[PosterService] Poster captured: {output_path}")
        return str(output_path)

    @staticmethod
    def generate_poster(data: Dict[str, Any], output_dir: str) -> str:
        """
        生成封面海报（HTML + PNG）

        Args:
            data: 封面数据
            output_dir: 输出目录

        Returns:
            PNG文件路径
        """
        output_dir = Path(output_dir).absolute()
        output_dir.mkdir(parents=True, exist_ok=True)

        html_path = output_dir / "poster.html"
        png_path = output_dir / "poster.png"

        # 生成HTML
        PosterService.generate_poster_html(data, str(html_path))

        # 截取PNG
        PosterService.capture_poster(str(html_path), str(png_path))

        return str(png_path)