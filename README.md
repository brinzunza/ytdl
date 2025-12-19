# YouTube Downloader (ytdl)

Download YouTube videos in source quality with format selection.

## Quick Setup

```bash
# Install dependencies
pip install yt-dlp

# Install FFmpeg (required)
brew install ffmpeg

# Optional: Install Node.js (helps with YouTube's protections)
brew install node
```

## Basic Usage

```bash
# Simple download
python3 ytdl.py "https://www.youtube.com/watch?v=VIDEO_ID" -o ~/Downloads

# Audio only (MP3)
python3 ytdl.py "URL" -o ~/Downloads --audio-only
```

## Download Specific Quality (Recommended)

**Step 1: List available formats**
```bash
yt-dlp -F "URL" --cookies ~/cookies.txt
```

Output shows:
```
ID  EXT   RESOLUTION
137 mp4   1920x1080   (1080p H.264 - plays in QuickTime)
248 webm  1920x1080   (1080p VP9 - better quality)
271 webm  2560x1440   (2K - best quality)
313 webm  3840x2160   (4K - if available)
```

**Step 2: Download by format ID**
```bash
# Download 2K quality (format 271)
python3 ytdl.py "URL" -o ~/Downloads -f 271 --cookies ~/cookies.txt
```

**Note**: VP9 formats (271, 313) require VLC player. QuickTime only plays H.264 (format 137).

## Setting Up Cookies (Required for Full Quality)

YouTube blocks high quality formats without authentication. Export cookies from your browser:

**Chrome**: Install [Get cookies.txt LOCALLY](https://chrome.google.com/webstore) extension
**Firefox**: Install "cookies.txt" extension

1. Visit youtube.com (login optional)
2. Click extension → Export cookies
3. Save to `~/cookies.txt`

Then use `--cookies ~/cookies.txt` with commands.

## Common Issues

**Limited to 360p or 403 errors**
→ Use cookies (see above)

**"n challenge solving failed" / "Signature solving failed"**
```bash
pip install --upgrade yt-dlp  # Update first
brew install node              # If still failing
```

**Video won't play**
→ VP9 formats need VLC player. QuickTime only plays H.264 (format 137)

**Other errors**
→ Update yt-dlp: `pip install --upgrade yt-dlp`
