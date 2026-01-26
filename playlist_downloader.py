import argparse
import shutil
import sys
from pathlib import Path

from yt_dlp import YoutubeDL


def ffmpeg_available() -> bool:
    return shutil.which("ffmpeg") is not None


def build_ydl_opts(
    output_dir: Path, format_string: str, concurrency: int, subtitles: bool, merge_output_format: str | None
) -> dict:
    outtmpl = str(output_dir / "%(playlist_index)03d - %(title).200B [%(id)s].%(ext)s")
    opts: dict = {
        # Highest quality: best video + best audio (merge requires ffmpeg)
        "format": format_string,
        "outtmpl": outtmpl,
        "noplaylist": False,
        "ignoreerrors": True,
        "retries": 10,
        "fragment_retries": 10,
        "concurrent_fragment_downloads": max(1, concurrency),
        "windowsfilenames": True,
        "restrictfilenames": False,
        "continuedl": True,
        "nopart": False,
        "overwrites": False,
        "no_warnings": True,
        "quiet": False,
        "progress_with_newline": False,
        "postprocessors": [],
    }

    if merge_output_format:
        opts["merge_output_format"] = merge_output_format

    if subtitles:
        opts.update(
            {
                "writesubtitles": True,
                "writeautomaticsub": True,
                "subtitleslangs": ["tr", "en", "en.*", "tr.*", "all"],
                "subtitlesformat": "best",
                # embed requires ffmpeg; yt-dlp will skip if not possible
                "embedsubtitles": True,
            }
        )

    return opts


def download(url: str, output_dir: Path, concurrency: int, subtitles: bool) -> int:
    output_dir.mkdir(parents=True, exist_ok=True)

    # If ffmpeg is missing, fallback to single-file best (usually lower than bestvideo+bestaudio).
    if ffmpeg_available():
        # Highest quality while guaranteeing MP4 output:
        # prefer MP4 video + M4A audio; fall back gracefully.
        fmt = "bestvideo[ext=mp4]+bestaudio[ext=m4a]/best[ext=mp4]/best"
        merge_fmt = "mp4"
    else:
        fmt = "best[ext=mp4]/best"
        merge_fmt = None

    ydl_opts = build_ydl_opts(
        output_dir=output_dir,
        format_string=fmt,
        concurrency=concurrency,
        subtitles=subtitles,
        merge_output_format=merge_fmt,
    )

    try:
        with YoutubeDL(ydl_opts) as ydl:
            ydl.download([url])
        return 0
    except Exception as e:
        print(f"\nError: {e}", file=sys.stderr)
        return 1


def parse_args() -> argparse.Namespace:
    p = argparse.ArgumentParser(
        description="Downloads all videos in a YouTube playlist in highest quality (bestvideo+bestaudio, merged with ffmpeg)."
    )
    p.add_argument("url", help="YouTube playlist URL")
    p.add_argument(
        "-o",
        "--output",
        default="downloads",
        help="Output folder (default: downloads)",
    )
    p.add_argument(
        "-c",
        "--concurrency",
        type=int,
        default=4,
        help="Concurrent fragment downloads (default: 4)",
    )
    p.add_argument(
        "--subtitles",
        action="store_true",
        help="Download subtitles and embed when possible",
    )
    return p.parse_args()


def main() -> int:
    args = parse_args()
    url = args.url.strip()
    out = Path(args.output).expanduser().resolve()

    if not (url.startswith("http://") or url.startswith("https://")):
        print("Invalid URL. Must start with 'https://...'.", file=sys.stderr)
        return 2

    if args.concurrency < 1 or args.concurrency > 32:
        print("concurrency must be between 1 and 32.", file=sys.stderr)
        return 2

    print(f"Output folder: {out}")
    if not ffmpeg_available():
        print(
            "Warning: ffmpeg not found. The script may not be able to merge bestvideo+bestaudio; it will fall back to 'best'.\n"
            "See README.md to install FFmpeg.",
            file=sys.stderr,
        )

    return download(url=url, output_dir=out, concurrency=args.concurrency, subtitles=args.subtitles)


if __name__ == "__main__":
    raise SystemExit(main())

