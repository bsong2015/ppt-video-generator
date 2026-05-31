"""
PPT视频生成 - 主入口脚本
一键运行：HTML渲染 → 截图 → 语音合成 → 字幕生成 → 视频生成 → 封面生成

支持命令行参数：
  --content: 内容文件路径 (slides_data.py)
  --output:  输出目录
  --clean:   清理输出目录
"""
import sys
import os
import asyncio
import argparse
import importlib.util

# 添加项目路径
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))

import config
from services.template_service import TemplateService
from services.screenshot_service import ScreenshotService
from services.tts_service import TTSService
from services.video_service import VideoService
from services.subtitle_service import SubtitleService
from services.poster_service import PosterService


def main():
    parser = argparse.ArgumentParser(description='PPT视频生成')
    parser.add_argument('--content', required=True, help='内容文件路径 (slides_data.py)')
    parser.add_argument('--output', default='output', help='输出目录')
    parser.add_argument('--clean', action='store_true', help='清理输出目录')
    args = parser.parse_args()

    # 动态导入内容文件
    spec = importlib.util.spec_from_file_location("slides_data", args.content)
    slides_module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(slides_module)
    slides_data = slides_module.slides_data
    POSTER_DATA = getattr(slides_module, 'POSTER_DATA', None)

    # 验证POSTER_DATA必填
    if POSTER_DATA is None:
        print(f"Error: POSTER_DATA not found in {args.content}")
        print("POSTER_DATA is required for poster generation.")
        sys.exit(1)

    # 设置输出目录
    config.set_output_dir(args.output)

    print("=" * 60)
    print("PPT视频生成")
    print("=" * 60)
    print(f"内容文件: {args.content}")
    print(f"输出目录: {args.output}")

    # 确保目录存在
    config.ensure_directories()

    # 可选：清理旧的输出文件
    if args.clean:
        print("\n[Step 0] Cleaning output directory...")
        config.clean_output()

    # ============ Step 1: 渲染HTML ============
    print("\n[Step 1] Rendering HTML slides...")
    print("-" * 40)

    html_files = []
    for i, slide in enumerate(slides_data, 1):
        slide_id = slide.get("id", f"slide-{i:03d}")
        html_path = config.HTML_DIR / f"{slide_id}.html"

        # 渲染HTML
        html_content = TemplateService.render_slide(slide)

        # 写入文件
        with open(html_path, 'w', encoding='utf-8') as f:
            f.write(html_content)

        html_files.append(html_path)
        print(f"  [{i:02d}/{len(slides_data)}] Generated: {html_path.name}")

    print(f"\n[Step 1] Completed: {len(html_files)} HTML files generated")

    # ============ Step 2: 截图生成PNG ============
    print("\n[Step 2] Capturing screenshots...")
    print("-" * 40)

    try:
        success_count = ScreenshotService.capture_all_slides(
            str(config.HTML_DIR),
            str(config.IMAGES_DIR),
            config.SCREENSHOT_WIDTH,
            config.SCREENSHOT_HEIGHT
        )
        print(f"\n[Step 2] Completed: {success_count} screenshots captured")
    except Exception as e:
        print(f"[Step 2] Error: {e}")
        print("  Note: Make sure Playwright is installed with 'uv run playwright install chromium'")
        return

    # ============ Step 3: 语音合成 ============
    print("\n[Step 3] Generating audio narration...")
    print("-" * 40)

    # 准备脚本数据
    scripts = [
        {"id": slide.get("id", f"slide-{i:03d}"), "script": slide.get("script", "")}
        for i, slide in enumerate(slides_data, 1)
    ]

    # 生成音频
    try:
        success_count, _ = asyncio.run(
            TTSService.generate_all_audios_with_timestamps(
                scripts,
                str(config.AUDIO_DIR),
                config.DEFAULT_VOICE,
                config.TTS_RATE
            )
        )
        print(f"\n[Step 3] Completed: {success_count} audio files generated")
    except Exception as e:
        print(f"[Step 3] Error: {e}")
        print("  Note: Make sure edge-tts is installed")
        return

    # ============ Step 4: 字幕生成 ============
    print("\n[Step 4] Generating subtitles...")
    print("-" * 40)

    try:
        # 获取音频时长列表
        durations = VideoService.get_durations_list(str(config.AUDIO_DIR))
        total_duration = sum(durations)
        print(f"[VideoService] Total audio duration: {total_duration:.1f}s ({total_duration/60:.1f}min)")

        # 根据音频时长生成字幕
        srt_path = config.VIDEO_DIR / "subtitles.srt"
        SubtitleService.generate_srt_from_audio_duration(slides_data, durations, str(srt_path))
        print(f"\n[Step 4] Completed: Subtitles generated")
    except Exception as e:
        print(f"[Step 4] Error: {e}")
        return

    # ============ Step 5: 视频合成 ============
    print("\n[Step 5] Generating final video...")
    print("-" * 40)

    try:
        output_path = VideoService.generate_video_with_subtitles(
            str(config.IMAGES_DIR),
            str(config.AUDIO_DIR),
            str(config.VIDEO_DIR),
            str(srt_path),
            config.VIDEO_WIDTH,
            config.VIDEO_HEIGHT
        )
        print(f"\n[Step 5] Video generated: {output_path}")
    except Exception as e:
        print(f"[Step 5] Error: {e}")
        print("  Note: Make sure FFmpeg is installed and in PATH")
        return

    # ============ Step 6: 封面海报生成 ============
    print("\n[Step 6] Generating poster...")
    print("-" * 40)

    try:
        poster_path = PosterService.generate_poster(POSTER_DATA, str(config.POSTER_DIR))
        print(f"\n[Step 6] Poster generated: {poster_path}")
    except Exception as e:
        print(f"[Step 6] Error: {e}")
        print("  Note: Poster generation requires Playwright")

    # ============ 完成 ============
    print("\n" + "=" * 60)
    print("全部完成！")
    print("=" * 60)
    print(f"\n输出目录: {config.OUTPUT_DIR}")
    print(f"  - HTML幻灯片: {config.HTML_DIR}")
    print(f"  - PNG截图: {config.IMAGES_DIR}")
    print(f"  - MP3音频: {config.AUDIO_DIR}")
    print(f"  - SRT字幕: {config.VIDEO_DIR / 'subtitles.srt'}")
    print(f"  - 最终视频: {config.VIDEO_DIR / 'final.mp4'}")
    print(f"  - 封面海报: {config.POSTER_DIR / 'poster.png'}")


if __name__ == "__main__":
    main()