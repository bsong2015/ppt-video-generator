"""
时长估算脚本 - 计算slides_data.py中解说文字的总时长
使用公式：Edge TTS实测语速4.5字/秒（+0%时），根据TTS_RATE动态调整
"""
import sys
import importlib.util
from pathlib import Path


def get_chars_per_second(rate: str = "+0%") -> float:
    """
    根据TTS_RATE返回语速

    Args:
        rate: TTS速率，如 "+0%", "+15%", "-10%"

    Returns:
        每秒处理的字数
    """
    base_speed = 4.5  # Edge TTS实测语速（+0%时）
    if rate.startswith("+"):
        percent = float(rate.replace("+", "").replace("%", ""))
        return base_speed * (1 + percent / 100)
    elif rate.startswith("-"):
        percent = float(rate.replace("-", "").replace("%", ""))
        return base_speed * (1 - percent / 100)
    else:
        return base_speed


def estimate_duration_from_slides(slides_path: str, rate: str = "+0%") -> dict:
    """
    从slides_data.py估算视频时长

    Args:
        slides_path: slides_data.py文件路径
        rate: TTS速率，如 "+0%", "+15%"

    Returns:
        dict: {
            'total_chars': 总字符数,
            'estimated_seconds': 预估时长(秒),
            'estimated_minutes': 预估时长(分钟),
            'slide_count': 幻灯片数量,
            'slides': [{ 'id': ..., 'chars': ..., 'seconds': ... }, ...]
        }
    """
    # 动态导入slides_data模块
    spec = importlib.util.spec_from_file_location("slides_data", slides_path)
    slides_module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(slides_module)

    slides = getattr(slides_module, 'slides_data', None)
    if slides is None:
        print(f"Error: No slides_data found in {slides_path}")
        sys.exit(1)

    chars_per_second = get_chars_per_second(rate)
    total_chars = 0
    slide_details = []

    for slide in slides:
        script = slide.get('script', '')
        chars = len(script)
        seconds = chars / chars_per_second

        total_chars += chars
        slide_details.append({
            'id': slide.get('id', 'unknown'),
            'chars': chars,
            'seconds': round(seconds, 1),
            'title': slide.get('title', {}).get('primary', '')
        })

    total_seconds = total_chars / chars_per_second

    return {
        'total_chars': total_chars,
        'estimated_seconds': round(total_seconds, 1),
        'estimated_minutes': round(total_seconds / 60, 1),
        'slide_count': len(slides),
        'slides': slide_details
    }


def main():
    if len(sys.argv) < 2:
        print("Usage: uv run python estimate_duration.py <slides_data.py> [--rate +X%]")
        print("Example: uv run python estimate_duration.py content/topic_slides.py")
        print("         uv run python estimate_duration.py content/topic_slides.py --rate +15%")
        sys.exit(1)

    slides_path = sys.argv[1]
    rate = "+0%"  # 默认正常速度

    # 检查是否有--rate参数
    if len(sys.argv) >= 4 and sys.argv[2] == "--rate":
        rate = sys.argv[3]

    if not Path(slides_path).exists():
        print(f"Error: File not found: {slides_path}")
        sys.exit(1)

    result = estimate_duration_from_slides(slides_path, rate)
    chars_per_second = get_chars_per_second(rate)

    print("=" * 60)
    print("时长估算结果")
    print("=" * 60)
    print(f"TTS速率: {rate} (语速: {chars_per_second}字/秒)")
    print(f"幻灯片数量: {result['slide_count']}")
    print(f"总字符数: {result['total_chars']}")
    print(f"预估时长: {result['estimated_seconds']}秒 ({result['estimated_minutes']}分钟)")
    print("")
    print("各幻灯片详情:")
    print("-" * 40)
    for slide in result['slides']:
        print(f"  [{slide['id']}] {slide['title'][:20] if slide['title'] else '无标题'}...")
        print(f"       字数: {slide['chars']}, 时长: {slide['seconds']}秒")

    return result


if __name__ == "__main__":
    main()