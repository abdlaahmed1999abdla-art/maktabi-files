from __future__ import annotations

import argparse

from editor import render_from_json


def main() -> None:
    parser = argparse.ArgumentParser(
        description="Render video project JSON via FFmpeg."
    )
    parser.add_argument("project", help="Path to project JSON file")
    parser.add_argument(
        "-o",
        "--output",
        default="out/final.mp4",
        help="Output MP4 path",
    )
    args = parser.parse_args()
    render_from_json(args.project, args.output)


if __name__ == "__main__":
    main()
