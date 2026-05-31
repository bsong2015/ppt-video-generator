"""
字幕服务 - 根据音频时长生成SRT字幕文件
"""
import re
from pathlib import Path
from typing import List, Dict


class SubtitleService:
    """字幕服务"""

    @staticmethod
    def generate_srt_from_audio_duration(slides_data: List[Dict], durations: List[float], output_path: str) -> str:
        """
        根据音频时长生成SRT字幕（每个slide的字幕时长与音频时长一致）

        Args:
            slides_data: 幻灯片数据列表（包含script）
            durations: 每个幻灯片的音频时长列表（秒）
            output_path: 输出SRT文件路径

        Returns:
            SRT文件路径
        """
        output_path = Path(output_path)
        output_path.parent.mkdir(parents=True, exist_ok=True)

        srt_content = ""
        subtitle_index = 1
        current_time = 0.0

        for slide, duration in zip(slides_data, durations):
            script = slide.get("script", "")
            if not script:
                current_time += duration
                continue

            # 将script按句子拆分
            sentences = SubtitleService._split_into_sentences(script)

            # 根据句子字符数比例分配时间（确保总时长等于音频时长）
            total_chars = sum(len(s) for s in sentences)

            for sentence in sentences:
                if not sentence.strip():
                    continue

                # 按字符数比例计算该句子的时长
                sentence_duration = (len(sentence) / total_chars) * duration

                # 如果句子太长，进一步拆分
                if len(sentence) > 25:
                    sub_parts = SubtitleService._split_long_sentence(sentence)
                    sub_duration = sentence_duration / len(sub_parts)

                    for part in sub_parts:
                        if not part.strip():
                            continue

                        srt_content += f"{subtitle_index}\n"
                        start_time = SubtitleService._format_srt_time(current_time)
                        end_time = SubtitleService._format_srt_time(current_time + sub_duration)
                        srt_content += f"{start_time} --> {end_time}\n"
                        srt_content += f"{part.strip()}\n\n"

                        subtitle_index += 1
                        current_time += sub_duration
                else:
                    srt_content += f"{subtitle_index}\n"
                    start_time = SubtitleService._format_srt_time(current_time)
                    end_time = SubtitleService._format_srt_time(current_time + sentence_duration)
                    srt_content += f"{start_time} --> {end_time}\n"
                    srt_content += f"{sentence.strip()}\n\n"

                    subtitle_index += 1
                    current_time += sentence_duration

        # 写入文件
        with open(output_path, 'w', encoding='utf-8') as f:
            f.write(srt_content)

        # 计算总时长
        total_duration = current_time
        print(f"[SubtitleService] Generated SRT file: {output_path}")
        print(f"[SubtitleService] Total subtitles: {subtitle_index - 1}, Total duration: {total_duration:.1f}s")

        return str(output_path)

    @staticmethod
    def _split_into_sentences(text: str) -> List[str]:
        """
        将文本按句号、问号、感叹号拆分成句子

        Args:
            text: 输入文本

        Returns:
            句子列表
        """
        # 使用正则表达式按标点符号拆分，保留标点符号
        sentences = re.split(r'([。！？；])', text)

        # 合并标点符号到句子中
        result = []
        for i in range(0, len(sentences) - 1, 2):
            if sentences[i].strip():
                result.append(sentences[i] + sentences[i+1])

        # 处理最后一个可能没有标点的片段
        if len(sentences) % 2 == 1 and sentences[-1].strip():
            result.append(sentences[-1])

        return result

    @staticmethod
    def _split_long_sentence(sentence: str, max_length: int = 20) -> List[str]:
        """
        将长句子进一步拆分（按逗号或字数）

        Args:
            sentence: 输入句子
            max_length: 每段最大长度

        Returns:
            拆分后的片段列表
        """
        if len(sentence) <= max_length:
            return [sentence]

        # 先尝试按逗号拆分
        parts = re.split(r'([，、])', sentence)

        result = []
        current_part = ""

        for i in range(0, len(parts)):
            part = parts[i]
            if len(current_part) + len(part) <= max_length:
                current_part += part
            else:
                if current_part.strip():
                    result.append(current_part)
                current_part = part

        if current_part.strip():
            result.append(current_part)

        # 如果逗号拆分后还有太长的片段，按字数硬拆
        final_result = []
        for part in result:
            if len(part) <= max_length:
                final_result.append(part)
            else:
                # 每max_length个字符拆分
                for j in range(0, len(part), max_length):
                    final_result.append(part[j:j+max_length])

        return final_result if final_result else [sentence]

    @staticmethod
    def _format_srt_time(seconds: float) -> str:
        """
        将秒数转换为SRT时间格式

        Args:
            seconds: 秒数

        Returns:
            格式化的时间字符串 (HH:MM:SS,mmm)
        """
        hours = int(seconds // 3600)
        minutes = int((seconds % 3600) // 60)
        secs = int(seconds % 60)
        millis = int((seconds % 1) * 1000)

        return f"{hours:02d}:{minutes:02d}:{secs:02d},{millis:03d}"