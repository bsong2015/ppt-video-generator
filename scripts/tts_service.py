"""
语音合成服务 - 使用Edge TTS，支持字幕时间戳
"""
import edge_tts
import asyncio
import os
import json
from pathlib import Path
from typing import List, Dict, Tuple


class TTSService:
    """语音合成服务"""

    # 默认中文语音
    DEFAULT_VOICE = "zh-CN-XiaoxiaoNeural"

    @staticmethod
    async def get_available_voices():
        """获取所有可用的Edge TTS语音"""
        voices = await edge_tts.list_voices()
        return [
            {
                'id': v['Name'],
                'name': v['FriendlyName'],
                'locale': v['Locale'],
                'gender': v['Gender']
            }
            for v in voices
        ]

    @staticmethod
    async def get_chinese_voices():
        """获取中文语音列表"""
        voices = await TTSService.get_available_voices()
        return [
            v for v in voices
            if v['locale'].startswith('zh-CN') or v['locale'].startswith('zh-TW') or v['locale'].startswith('zh-HK')
        ]

    @staticmethod
    async def generate_audio_with_timestamps(text: str, output_path: str, timestamps_path: str, voice: str = None, rate: str = "+0%", max_retries: int = 3) -> Tuple[bool, List[Dict]]:
        """
        生成音频文件并获取字幕时间戳

        Args:
            text: 要转换的文本
            output_path: 输出MP3路径
            timestamps_path: 输出时间戳JSON路径
            voice: 语音ID
            rate: TTS速率（如"+15%"加速15%，"-10%"减慢10%）
            max_retries: 最大重试次数

        Returns:
            (是否成功, 时间戳列表)
        """
        if voice is None:
            voice = TTSService.DEFAULT_VOICE

        for attempt in range(max_retries):
            try:
                print(f"[TTSService] Generating audio with timestamps (attempt {attempt + 1}/{max_retries}): {text[:50]}...")

                communicate = edge_tts.Communicate(text, voice, rate=rate)

                # 收集字幕时间戳
                subtitles = []

                # 使用stream方式获取字幕数据
                with open(output_path, "wb") as audio_file:
                    async for chunk in communicate.stream():
                        if chunk["type"] == "audio":
                            audio_file.write(chunk["data"])
                        elif chunk["type"] == "WordBoundary":
                            # WordBoundary 包含每个词的时间信息
                            word_info = {
                                "text": chunk.get("text", ""),
                                "start": chunk.get("offset", 0) / 10000000,  # 转换为秒
                                "end": (chunk.get("offset", 0) + chunk.get("duration", 0)) / 10000000,
                            }
                            subtitles.append(word_info)

                # 验证文件
                if os.path.exists(output_path):
                    file_size = os.path.getsize(output_path)
                    if file_size > 0:
                        print(f"[TTSService] Audio generated: {output_path} ({file_size} bytes)")

                        # 保存时间戳到JSON文件
                        with open(timestamps_path, 'w', encoding='utf-8') as f:
                            json.dump(subtitles, f, ensure_ascii=False, indent=2)

                        print(f"[TTSService] Timestamps saved: {timestamps_path} ({len(subtitles)} words)")
                        return True, subtitles

                if attempt < max_retries - 1:
                    await asyncio.sleep(1)
                    continue

            except Exception as e:
                print(f"[TTSService] Error: {e}")
                if os.path.exists(output_path):
                    try:
                        os.remove(output_path)
                    except:
                        pass
                if os.path.exists(timestamps_path):
                    try:
                        os.remove(timestamps_path)
                    except:
                        pass
                if attempt < max_retries - 1:
                    await asyncio.sleep(1)
                    continue

        return False, []

    @staticmethod
    async def generate_all_audios_with_timestamps(scripts: list, output_dir: str, voice: str = None, rate: str = "+0%") -> Tuple[int, Dict[str, List[Dict]]]:
        """
        批量生成所有音频和时间戳

        Args:
            scripts: 脚本列表 [{id: ..., script: ...}, ...]
            output_dir: 输出目录
            voice: 语音ID
            rate: TTS速率（如"+15%"加速15%）

        Returns:
            (成功生成的数量, 时间戳字典 {slide_id: [word_info, ...]})
        """
        if voice is None:
            voice = TTSService.DEFAULT_VOICE

        output_dir = Path(output_dir)
        output_dir.mkdir(parents=True, exist_ok=True)

        # 创建时间戳子目录
        timestamps_dir = output_dir / "timestamps"
        timestamps_dir.mkdir(parents=True, exist_ok=True)

        success_count = 0
        all_timestamps = {}

        for i, script_data in enumerate(scripts):
            slide_id = script_data.get("id", f"slide-{i + 1:03d}")
            text = script_data.get("script", "")

            if not text:
                print(f"[TTSService] Skipping {slide_id}: empty script")
                continue

            output_path = output_dir / f"{slide_id}.mp3"
            timestamps_path = timestamps_dir / f"{slide_id}.json"

            print(f"[TTSService] Processing {slide_id}: {text[:50]}...")

            success, timestamps = await TTSService.generate_audio_with_timestamps(
                text, str(output_path), str(timestamps_path), voice, rate
            )

            if success:
                success_count += 1
                all_timestamps[slide_id] = timestamps

        print(f"[TTSService] Generated {success_count}/{len(scripts)} audio files with timestamps")
        return success_count, all_timestamps

    @staticmethod
    def generate_all_audios_sync(scripts: list, output_dir: str, voice: str = None, rate: str = "+0%") -> int:
        """
        同步版本的批量生成（用于main.py调用）- 包含时间戳
        """
        success_count, _ = asyncio.run(TTSService.generate_all_audios_with_timestamps(scripts, output_dir, voice, rate))
        return success_count

    @staticmethod
    def load_timestamps(audio_dir: str) -> Dict[str, List[Dict]]:
        """
        加载已保存的时间戳文件

        Args:
            audio_dir: 音频目录（包含timestamps子目录）

        Returns:
            时间戳字典 {slide_id: [word_info, ...]}
        """
        audio_dir = Path(audio_dir)
        timestamps_dir = audio_dir / "timestamps"

        if not timestamps_dir.exists():
            return {}

        timestamps = {}
        for json_file in sorted(timestamps_dir.glob("*.json")):
            slide_id = json_file.stem
            with open(json_file, 'r', encoding='utf-8') as f:
                timestamps[slide_id] = json.load(f)

        return timestamps