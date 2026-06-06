#!/usr/bin/env python3
"""Download the audio track of YouTube videos (or playlists) as MP3 files.

Usage:
    python3 download_mp3.py <url> [<url> ...] [-o OUTPUT_DIR] [-q QUALITY] [--playlist]

The destination folder can be set with -o/--output-dir, with the
YTMP3_OUTPUT_DIR environment variable, or it falls back to ~/Music/YouTube.
"""

import argparse
import os
import shutil
import subprocess
import sys

from yt_dlp import YoutubeDL

DEFAULT_OUTPUT_DIR = os.environ.get("YTMP3_OUTPUT_DIR") or os.path.join(
    os.path.expanduser("~"), "Music", "YouTube"
)


def _runs(binary_path):
    try:
        subprocess.run(
            [binary_path, "-version"],
            stdout=subprocess.DEVNULL,
            stderr=subprocess.DEVNULL,
            check=True,
        )
        return True
    except (OSError, subprocess.CalledProcessError):
        return False


def find_ffmpeg():
    """Locate a working ffmpeg binary: a system install first (verified to
    actually run), then the statically-linked copy bundled by the optional
    imageio-ffmpeg package."""
    system_ffmpeg = shutil.which("ffmpeg")
    if system_ffmpeg and _runs(system_ffmpeg):
        return system_ffmpeg

    try:
        import imageio_ffmpeg

        bundled = imageio_ffmpeg.get_ffmpeg_exe()
        if _runs(bundled):
            return bundled
    except ImportError:
        pass

    return None


def build_ydl_options(output_dir, quality, download_playlist):
    ffmpeg_location = find_ffmpeg()

    options = {
        "format": "bestaudio/best",
        "outtmpl": os.path.join(output_dir, "%(title)s.%(ext)s"),
        "noplaylist": not download_playlist,
        "ignoreerrors": True,
        "postprocessors": [
            {
                "key": "FFmpegExtractAudio",
                "preferredcodec": "mp3",
                "preferredquality": quality,
            },
            {"key": "FFmpegMetadata"},
        ],
    }
    if ffmpeg_location:
        options["ffmpeg_location"] = ffmpeg_location
    return options, ffmpeg_location


def parse_args(argv):
    parser = argparse.ArgumentParser(
        description="Download the audio of YouTube videos as MP3 files."
    )
    parser.add_argument("urls", nargs="+", help="One or more YouTube video/playlist URLs")
    parser.add_argument(
        "-o",
        "--output-dir",
        default=DEFAULT_OUTPUT_DIR,
        help=f"Destination folder for the MP3 files (default: {DEFAULT_OUTPUT_DIR})",
    )
    parser.add_argument(
        "-q",
        "--quality",
        default="192",
        help="MP3 bitrate in kbps, e.g. 128, 192, 320 (default: 192)",
    )
    parser.add_argument(
        "--playlist",
        action="store_true",
        help="If a URL points to a playlist, download every video in it "
        "(by default only the single linked video is downloaded)",
    )
    return parser.parse_args(argv)


def main(argv=None):
    args = parse_args(argv if argv is not None else sys.argv[1:])

    output_dir = os.path.abspath(os.path.expanduser(args.output_dir))
    os.makedirs(output_dir, exist_ok=True)

    options, ffmpeg_location = build_ydl_options(output_dir, args.quality, args.playlist)
    if ffmpeg_location is None:
        print(
            "Warning: ffmpeg was not found on your system and the optional "
            "'imageio-ffmpeg' package is not installed either. The MP3 "
            "conversion step will fail.\n"
            "Install ffmpeg (e.g. 'sudo apt install ffmpeg', 'brew install "
            "ffmpeg') or run 'pip install imageio-ffmpeg' as a fallback.",
            file=sys.stderr,
        )

    print(f"Saving MP3 files to: {output_dir}")

    exit_code = 0
    with YoutubeDL(options) as ydl:
        result = ydl.download(args.urls)
        if result:
            exit_code = result

    if exit_code == 0:
        print("Done.")
    else:
        print("Finished with errors - see the messages above.", file=sys.stderr)
    return exit_code


if __name__ == "__main__":
    sys.exit(main())
