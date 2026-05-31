"""
PPT视频生成 - 配置参数
"""
import os
from pathlib import Path

# 项目根目录
PROJECT_ROOT = Path(__file__).parent

# 输出目录（默认值，可通过 set_output_dir 修改）
OUTPUT_DIR = None
HTML_DIR = None
IMAGES_DIR = None
AUDIO_DIR = None
VIDEO_DIR = None
POSTER_DIR = None

# 截图参数
SCREENSHOT_WIDTH = 1280
SCREENSHOT_HEIGHT = 720

# 视频参数
VIDEO_WIDTH = 1280
VIDEO_HEIGHT = 720
VIDEO_FPS = 30

# 默认语音
DEFAULT_VOICE = "zh-CN-XiaoxiaoNeural"

# TTS速率（用于控制视频时长）
# "+0%" = 正常速度，"+15%" = 加速15%（缩短时长约13%）
TTS_RATE = "+0%"

def set_output_dir(output_path: str):
    """设置输出目录"""
    global OUTPUT_DIR, HTML_DIR, IMAGES_DIR, AUDIO_DIR, VIDEO_DIR, POSTER_DIR
    OUTPUT_DIR = Path(output_path)
    HTML_DIR = OUTPUT_DIR / "html"
    IMAGES_DIR = OUTPUT_DIR / "images"
    AUDIO_DIR = OUTPUT_DIR / "audio"
    VIDEO_DIR = OUTPUT_DIR / "video"
    POSTER_DIR = OUTPUT_DIR / "poster"

# 确保目录存在
def ensure_directories():
    """确保所有必要目录存在"""
    for directory in [HTML_DIR, IMAGES_DIR, AUDIO_DIR, VIDEO_DIR, POSTER_DIR]:
        if directory:
            directory.mkdir(parents=True, exist_ok=True)

# 清理输出目录
def clean_output():
    """清理输出目录中的所有文件"""
    import shutil
    for directory in [HTML_DIR, IMAGES_DIR, AUDIO_DIR, VIDEO_DIR, POSTER_DIR]:
        if directory and directory.exists():
            for file in directory.glob("*"):
                if file.is_file():
                    file.unlink()
                    print(f"[Config] Removed: {file}")