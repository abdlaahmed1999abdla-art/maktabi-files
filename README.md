# Video Editor Project
مشروع محرر فيديو ومونتاج (قص، دمج، إضافة صوت، وتصدير).

## Render a project

Install the Python dependency and ensure the FFmpeg executable (including the
`libx264` encoder) is available on `PATH`. Then run:

```sh
python3 -m pip install -r requirements.txt
python3 src/cli.py project.json --output out/final.mp4
```

The project JSON accepts a `clips` array with `path`, `start`, and `duration`
for each clip, and an optional `volume` per clip. Optional project settings are
`width`, `height`, `fps`, `crossfade`, `subtitle_srt`, `bgm_path`, and
`bgm_volume`.

To build and download project JSON in a browser, open `web/index.html`.
