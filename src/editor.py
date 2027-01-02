import subprocess
from pathlib import Path

def cut_clip(input_path: str, output_path: str, start: str, duration: str) -> None:
    subprocess.run(["ffmpeg", "-y", "-ss", start, "-t", duration, "-i", input_path, "-c:v", "libx264", "-c:a", "aac", output_path], check=True)

def concat_clips(clip_paths: list[str], output_path: str) -> None:
    p = Path("clips.txt")
    p.write_text("\n".join(f"file '{Path(x).resolve()}'" for x in clip_paths), encoding="utf-8")
    subprocess.run(["ffmpeg", "-y", "-f", "concat", "-safe", "0", "-i", str(p), "-c", "copy", output_path], check=True)
    p.unlink(missing_ok=True)
