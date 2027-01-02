from __future__ import annotations

import json
import subprocess
from dataclasses import dataclass
from pathlib import Path


@dataclass
class Clip:
    path: str
    start: float
    duration: float
    volume: float = 1.0


def cut_clip(input_path: str, output_path: str, start: str, duration: str) -> None:
    subprocess.run(
        [
            "ffmpeg",
            "-y",
            "-ss",
            start,
            "-t",
            duration,
            "-i",
            input_path,
            "-c:v",
            "libx264",
            "-c:a",
            "aac",
            output_path,
        ],
        check=True,
    )


def concat_clips(clip_paths: list[str], output_path: str) -> None:
    concat_file = Path("clips.txt")
    concat_file.write_text(
        "\n".join(f"file '{Path(path).resolve()}'" for path in clip_paths),
        encoding="utf-8",
    )
    try:
        subprocess.run(
            [
                "ffmpeg",
                "-y",
                "-f",
                "concat",
                "-safe",
                "0",
                "-i",
                str(concat_file),
                "-c",
                "copy",
                output_path,
            ],
            check=True,
        )
    finally:
        concat_file.unlink(missing_ok=True)


def _run_ffmpeg(args: list[str]) -> None:
    subprocess.run(["ffmpeg", "-y", *args], check=True)


def render_project(
    clips: list[Clip],
    output_path: str,
    width: int = 1920,
    height: int = 1080,
    fps: int = 30,
    crossfade: float = 0.5,
    subtitle_srt: str | None = None,
    bgm_path: str | None = None,
    bgm_volume: float = 0.25,
) -> None:
    if not clips:
        raise ValueError("Clips list cannot be empty.")

    cmd: list[str] = []
    for clip in clips:
        cmd.extend(["-ss", str(clip.start), "-t", str(clip.duration), "-i", clip.path])

    bgm_index = len(clips)
    if bgm_path:
        cmd.extend(["-stream_loop", "-1", "-i", bgm_path])

    filters: list[str] = []
    video_labels: list[str] = []
    audio_labels: list[str] = []

    for i, clip in enumerate(clips):
        video_label = f"v{i}"
        audio_label = f"a{i}"
        filters.append(
            f"[{i}:v]scale={width}:{height}:force_original_aspect_ratio=decrease,"
            f"pad={width}:{height}:(ow-iw)/2:(oh-ih)/2,setsar=1,fps={fps},"
            f"format=yuv420p[{video_label}]"
        )
        filters.append(
            f"[{i}:a]aformat=sample_fmts=fltp:channel_layouts=stereo:"
            f"sample_rates=48000,volume={clip.volume}[{audio_label}]"
        )
        video_labels.append(video_label)
        audio_labels.append(audio_label)

    current_video = video_labels[0]
    current_audio = audio_labels[0]

    for i in range(1, len(clips)):
        offset = max(
            0.0,
            sum(clip.duration for clip in clips[:i]) - crossfade * i,
        )
        next_video = f"vx{i}"
        next_audio = f"ax{i}"
        filters.append(
            f"[{current_video}][{video_labels[i]}]xfade=transition=fade:"
            f"duration={crossfade}:offset={offset}[{next_video}]"
        )
        filters.append(
            f"[{current_audio}][{audio_labels[i]}]acrossfade=d={crossfade}[{next_audio}]"
        )
        current_video, current_audio = next_video, next_audio

    if subtitle_srt:
        escaped_srt = (
            str(Path(subtitle_srt).resolve())
            .replace("\\", "/")
            .replace(":", "\\:")
        )
        filters.append(f"[{current_video}]subtitles='{escaped_srt}'[vout]")
        current_video = "vout"

    if bgm_path:
        filters.append(
            f"[{bgm_index}:a]aformat=sample_fmts=fltp:channel_layouts=stereo:"
            f"sample_rates=48000,volume={bgm_volume}[bgm]"
        )
        filters.append(
            f"[{current_audio}][bgm]amix=inputs=2:duration=first:"
            f"dropout_transition=2[aout]"
        )
        current_audio = "aout"

    Path(output_path).parent.mkdir(parents=True, exist_ok=True)
    cmd.extend(
        [
            "-filter_complex",
            ";".join(filters),
            "-map",
            f"[{current_video}]",
            "-map",
            f"[{current_audio}]",
            "-c:v",
            "libx264",
            "-preset",
            "medium",
            "-crf",
            "18",
            "-c:a",
            "aac",
            "-b:a",
            "192k",
            "-movflags",
            "+faststart",
            output_path,
        ]
    )
    _run_ffmpeg(cmd)


def render_from_json(project_json: str, output_path: str) -> None:
    data = json.loads(Path(project_json).read_text(encoding="utf-8"))
    clips = [Clip(**clip) for clip in data["clips"]]
    render_project(
        clips=clips,
        output_path=output_path,
        width=data.get("width", 1920),
        height=data.get("height", 1080),
        fps=data.get("fps", 30),
        crossfade=data.get("crossfade", 0.5),
        subtitle_srt=data.get("subtitle_srt"),
        bgm_path=data.get("bgm_path"),
        bgm_volume=data.get("bgm_volume", 0.25),
    )
