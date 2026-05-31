"""
视频合成服务 - 使用FFmpeg将图片和音频合成为视频
"""
import subprocess
import os
import re
from pathlib import Path


class VideoService:
    """视频合成服务"""

    @staticmethod
    def get_audio_duration(audio_path: str) -> float:
        """
        获取音频时长

        Args:
            audio_path: 音频文件路径

        Returns:
            时长（秒）
        """
        cmd = [
            'ffmpeg',
            '-i', audio_path,
            '-f', 'null',
            '-'
        ]

        try:
            result = subprocess.run(cmd, capture_output=True, text=True, timeout=30)

            # 解析时长
            match = re.search(r'time=(\d+):(\d+):(\d+\.\d+)', result.stderr)
            if match:
                hours = int(match.group(1))
                minutes = int(match.group(2))
                seconds = float(match.group(3))
                return hours * 3600 + minutes * 60 + seconds

            # 备用解析
            duration_match = re.search(r'Duration: (\d+):(\d+):([\d.]+)', result.stderr)
            if duration_match:
                hours = int(duration_match.group(1))
                minutes = int(duration_match.group(2))
                seconds = float(duration_match.group(3))
                return hours * 3600 + minutes * 60 + seconds

        except Exception as e:
            print(f"[VideoService] Error getting duration: {e}")

        # 默认值
        print(f"[VideoService] Using default duration 5s for {audio_path}")
        return 5.0

    @staticmethod
    def generate_video(images_dir: str, audio_dir: str, output_dir: str, width: int = 1280, height: int = 720) -> str:
        """
        生成视频（不带字幕）

        Args:
            images_dir: 图片目录
            audio_dir: 音频目录
            output_dir: 输出目录
            width: 视频宽度
            height: 视频高度

        Returns:
            输出视频路径
        """
        output_dir = Path(output_dir)
        output_dir.mkdir(parents=True, exist_ok=True)

        # 获取排序后的文件
        images = sorted(Path(images_dir).glob("*.png"))
        audios = sorted(Path(audio_dir).glob("*.mp3"))

        if not images:
            raise Exception(f"No images found in {images_dir}")

        if not audios:
            raise Exception(f"No audio files found in {audio_dir}")

        print(f"[VideoService] Found {len(images)} images and {len(audios)} audio files")

        # 获取每个音频的时长
        durations = []
        for audio in audios:
            duration = VideoService.get_audio_duration(str(audio))
            durations.append(duration)
            print(f"[VideoService] {audio.name}: {duration:.2f}s")

        # 创建concat文件
        concat_file = output_dir / "concat.txt"
        with open(concat_file, 'w', encoding='utf-8') as f:
            for img, duration in zip(images, durations):
                # 将Windows路径转换为正斜杠格式（FFmpeg concat demuxer兼容）
                img_path = str(img.absolute()).replace('\\', '/')
                f.write(f"file '{img_path}'\n")
                f.write(f"duration {duration}\n")
            # 最后一帧重复（FFmpeg concat demuxer要求）
            if images:
                last_img_path = str(images[-1].absolute()).replace('\\', '/')
                f.write(f"file '{last_img_path}'\n")

        # 第一步：生成视频
        temp_video = output_dir / "temp_video.mp4"

        cmd = [
            'ffmpeg',
            '-y',
            '-f', 'concat',
            '-safe', '0',
            '-i', str(concat_file.absolute()).replace('\\', '/'),
            '-vf', f'scale={width}:{height}:force_original_aspect_ratio=decrease,pad={width}:{height}:(ow-iw)/2:(oh-ih)/2',
            '-c:v', 'libx264',
            '-pix_fmt', 'yuv420p',
            '-r', '30',
            str(temp_video.absolute()).replace('\\', '/')
        ]

        print("[VideoService] Generating video from images...")
        subprocess.run(cmd, check=True, timeout=300)

        # 第二步：添加音频
        audio_concat = output_dir / "audio_concat.txt"
        with open(audio_concat, 'w', encoding='utf-8') as f:
            for audio in audios:
                # 将Windows路径转换为正斜杠格式（FFmpeg concat demuxer兼容）
                audio_path = str(audio.absolute()).replace('\\', '/')
                f.write(f"file '{audio_path}'\n")

        output_path = output_dir / "final.mp4"

        cmd = [
            'ffmpeg',
            '-y',
            '-f', 'concat',
            '-safe', '0',
            '-i', str(audio_concat.absolute()).replace('\\', '/'),
            '-i', str(temp_video.absolute()).replace('\\', '/'),
            '-c:v', 'copy',
            '-c:a', 'aac',
            '-shortest',
            str(output_path.absolute()).replace('\\', '/')
        ]

        print("[VideoService] Adding audio to video...")
        subprocess.run(cmd, check=True, timeout=300)

        # 清理临时文件
        if temp_video.exists():
            temp_video.unlink()
        if concat_file.exists():
            concat_file.unlink()
        if audio_concat.exists():
            audio_concat.unlink()

        print(f"[VideoService] Video generated: {output_path}")
        return str(output_path)

    @staticmethod
    def generate_video_with_subtitles(images_dir: str, audio_dir: str, output_dir: str,
                                        srt_path: str, width: int = 1280, height: int = 720) -> str:
        """
        生成带字幕的视频

        Args:
            images_dir: 图片目录
            audio_dir: 音频目录
            output_dir: 输出目录
            srt_path: SRT字幕文件路径
            width: 视频宽度
            height: 视频高度

        Returns:
            输出视频路径
        """
        output_dir = Path(output_dir)
        output_dir.mkdir(parents=True, exist_ok=True)

        # 获取排序后的文件
        images = sorted(Path(images_dir).glob("*.png"))
        audios = sorted(Path(audio_dir).glob("*.mp3"))

        if not images:
            raise Exception(f"No images found in {images_dir}")

        if not audios:
            raise Exception(f"No audio files found in {audio_dir}")

        print(f"[VideoService] Found {len(images)} images and {len(audios)} audio files")

        # 获取每个音频的时长
        durations = []
        for audio in audios:
            duration = VideoService.get_audio_duration(str(audio))
            durations.append(duration)
            print(f"[VideoService] {audio.name}: {duration:.2f}s")

        # 创建concat文件
        concat_file = output_dir / "concat.txt"
        with open(concat_file, 'w', encoding='utf-8') as f:
            for img, duration in zip(images, durations):
                # 将Windows路径转换为正斜杠格式（FFmpeg concat demuxer兼容）
                img_path = str(img.absolute()).replace('\\', '/')
                f.write(f"file '{img_path}'\n")
                f.write(f"duration {duration}\n")
            # 最后一帧重复（FFmpeg concat demuxer要求）
            if images:
                last_img_path = str(images[-1].absolute()).replace('\\', '/')
                f.write(f"file '{last_img_path}'\n")

        # 第一步：生成视频
        temp_video = output_dir / "temp_video.mp4"

        cmd = [
            'ffmpeg',
            '-y',
            '-f', 'concat',
            '-safe', '0',
            '-i', str(concat_file.absolute()).replace('\\', '/'),
            '-vf', f'scale={width}:{height}:force_original_aspect_ratio=decrease,pad={width}:{height}:(ow-iw)/2:(oh-ih)/2',
            '-c:v', 'libx264',
            '-pix_fmt', 'yuv420p',
            '-r', '30',
            str(temp_video.absolute()).replace('\\', '/')
        ]

        print("[VideoService] Generating video from images...")
        subprocess.run(cmd, check=True, timeout=300)

        # 第二步：添加音频和字幕
        audio_concat = output_dir / "audio_concat.txt"
        with open(audio_concat, 'w', encoding='utf-8') as f:
            for audio in audios:
                # 将Windows路径转换为正斜杠格式（FFmpeg concat demuxer兼容）
                audio_path = str(audio.absolute()).replace('\\', '/')
                f.write(f"file '{audio_path}'\n")

        output_path = output_dir / "final.mp4"

        # 获取字幕文件的相对路径（相对于视频输出目录）
        srt_file_name = Path(srt_path).name
        srt_path_for_ffmpeg = srt_file_name  # 使用相对路径，字幕文件在同一目录

        # 字幕滤镜样式设置（MarginV减小，字幕更靠近底部）
        subtitle_filter = f"subtitles='{srt_path_for_ffmpeg}':force_style='FontSize=24,FontName=Microsoft YaHei,PrimaryColour=&HFFFFFF&,OutlineColour=&H000000&,Outline=2,Shadow=1,MarginV=20'"

        cmd = [
            'ffmpeg',
            '-y',
            '-f', 'concat',
            '-safe', '0',
            '-i', str(audio_concat.absolute()).replace('\\', '/'),
            '-i', str(temp_video.absolute()).replace('\\', '/'),
            '-vf', subtitle_filter,
            '-c:v', 'libx264',
            '-c:a', 'aac',
            '-shortest',
            str(output_path.absolute()).replace('\\', '/')
        ]

        print("[VideoService] Adding audio and subtitles to video...")
        # 在输出目录中运行ffmpeg，以便相对路径能找到字幕文件
        subprocess.run(cmd, check=True, timeout=300, cwd=str(output_dir))

        # 清理临时文件
        if temp_video.exists():
            temp_video.unlink()
        if concat_file.exists():
            concat_file.unlink()
        if audio_concat.exists():
            audio_concat.unlink()

        print(f"[VideoService] Video with subtitles generated: {output_path}")
        return str(output_path)

    @staticmethod
    def get_durations_list(audio_dir: str) -> list:
        """
        获取所有音频的时长列表

        Args:
            audio_dir: 音频目录

        Returns:
            时长列表
        """
        audios = sorted(Path(audio_dir).glob("*.mp3"))
        durations = []
        for audio in audios:
            duration = VideoService.get_audio_duration(str(audio))
            durations.append(duration)
        return durations