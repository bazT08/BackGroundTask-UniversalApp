---
name: youtube-mp3
description: Download the audio of a YouTube video (or playlist) as an MP3 and save it to a music folder, using this repo's download_mp3.py script. Use whenever the user shares a YouTube link and wants it as MP3/audio/song/track, or asks to "download this video as mp3" / "grab the audio from this video".
---

You're helping the user grab music from YouTube as MP3 files via the
`download_mp3.py` script that lives in `youtube-mp3-downloader/` at the
repo root.

**Flow:**

1. Get the YouTube link(s). If the user hasn't given one yet, ask for it.
2. Destination folder:
   - If the user names a folder, use it (`-o "<folder>"`).
   - Otherwise just use the script's default (`~/Music/YouTube`, or
     `$YTMP3_OUTPUT_DIR` if set) — don't ask, it's already sensible.
3. Make sure the dependencies are installed before the first run:
   check if `yt-dlp` is importable (`python3 -c "import yt_dlp"`); if not,
   run `pip install -r youtube-mp3-downloader/requirements.txt`.
4. Run it:
   ```
   python3 youtube-mp3-downloader/download_mp3.py "<url>" [-o "<folder>"] [-q <kbps>] [--playlist]
   ```
   - Only add `--playlist` if the user explicitly wants every track of a
     playlist, not just the linked video.
   - Only add `-q` if the user asks for a specific bitrate (default 192).
   - Multiple links can be passed in one call.
5. Report back plainly: where the MP3(s) landed, and any errors as-is
   (age-restricted, region-locked, video removed, etc.) — don't try to work
   around download restrictions.

If the link is clearly to an official artist channel or a commercial
release, a brief one-line reminder that downloads should be limited to
content the user has the right to keep (their own uploads, royalty-free
music, content licensed for download) is appropriate — keep it short and
don't lecture on every single link.
