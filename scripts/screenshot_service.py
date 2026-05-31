"""
截图服务 - 使用Playwright渲染HTML并截图
自动检测系统中已安装的Chromium浏览器
"""
import os
from pathlib import Path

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


class ScreenshotService:
    """截图服务"""

    @staticmethod
    def capture_slide(html_path: str, output_path: str, width: int = 1280, height: int = 720) -> bool:
        """
        截取单个幻灯片

        Args:
            html_path: HTML文件路径
            output_path: 输出PNG路径
            width: 截图宽度 (默认1280)
            height: 截图高度 (默认720)

        Returns:
            是否成功
        """
        try:
            chromium_path = find_chromium_path()

            with sync_playwright() as p:
                if chromium_path:
                    browser = p.chromium.launch(executable_path=chromium_path)
                else:
                    browser = p.chromium.launch()  # fallback

                page = browser.new_page(viewport={"width": width, "height": height})

                # 加载HTML文件（添加超时）
                page.goto(f"file://{html_path}", timeout=15000)

                # 等待页面加载完成（不等待外部网络请求）
                page.wait_for_load_state("load", timeout=10000)

                # 截图 - 使用元素截图确保完整性
                slide_element = page.locator('.slide')
                slide_element.screenshot(path=output_path)

                browser.close()

            return True
        except Exception as e:
            print(f"[ScreenshotService] Error capturing {html_path}: {e}")
            return False

    @staticmethod
    def capture_all_slides(html_dir: str, output_dir: str, width: int = 1280, height: int = 720) -> int:
        """
        截取所有幻灯片（复用浏览器实例）

        Args:
            html_dir: HTML文件目录
            output_dir: 输出PNG目录
            width: 截图宽度
            height: 截图高度

        Returns:
            成功截取的数量
        """
        html_dir = Path(html_dir)
        output_dir = Path(output_dir)

        # 确保输出目录存在
        output_dir.mkdir(parents=True, exist_ok=True)

        # 获取所有HTML文件并排序
        html_files = sorted(html_dir.glob("*.html"))

        success_count = 0
        chromium_path = find_chromium_path()

        # 复用浏览器实例
        with sync_playwright() as p:
            if chromium_path:
                browser = p.chromium.launch(executable_path=chromium_path)
            else:
                browser = p.chromium.launch()

            for html_file in html_files:
                slide_id = html_file.stem  # 如 slide-001
                output_path = output_dir / f"{slide_id}.png"

                print(f"[ScreenshotService] Capturing {html_file.name} -> {output_path.name}")

                try:
                    page = browser.new_page(viewport={"width": width, "height": height})

                    # 加载HTML文件（添加超时）
                    page.goto(f"file://{html_file.absolute()}", timeout=15000)

                    # 等待页面加载完成
                    page.wait_for_load_state("load", timeout=10000)

                    # 截图
                    slide_element = page.locator('.slide')
                    slide_element.screenshot(path=str(output_path.absolute()))

                    page.close()
                    success_count += 1
                except Exception as e:
                    print(f"[ScreenshotService] Error capturing {html_file}: {e}")

            browser.close()

        print(f"[ScreenshotService] Captured {success_count}/{len(html_files)} slides")
        return success_count