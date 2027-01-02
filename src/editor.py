import subprocess
from pathlib import Path

def cut_clip(input_path: str, output_path: str, start: str, duration: str) -> None:
    cmd = ["ffmpeg", "-y", "-ss", start, "-t", duration, "-i", input_path, "-c:v", "libx264", "-c:a", "aac", output_path]
    subprocess.run(cmd, check=True)

def concat_clips(clip_paths: list[str], output_path: str) -> None:
    list_file = Path("clips.txt")
    list_file.write_text("\n".join(f"file '{Path(p).resolve()}'" for p in clip_paths), encoding="utf-8")
    subprocess.run(["ffmpeg", "-y", "-f", "concat", "-safe", "0", "-i", str(list_file), "-c", "copy", output_path], check=True)
    list_file.unlink(missing_ok=True)
