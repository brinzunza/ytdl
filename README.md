# YouTube Downloader (ytdl)

Download YouTube videos in source quality with format selection.

## Quick Setup

```bash
# 1. Install dependencies
pip install yt-dlp
brew install ffmpeg
brew install node  # Optional, helps with YouTube protections

# 2. Setup cookies (see below)

# 3. Load shortcuts
source ytdl-setup.sh
```

## Easy Commands (After Setup)

```bash
# List all formats
ytlist "VIDEO_URL"

# Download best quality automatically (2K/4K)
ytbest "VIDEO_URL"

# Download specific format
ytget "VIDEO_URL" 271    # 271 = 2K quality

# Download audio only
ytmp3 "VIDEO_URL"
```

## Manual Commands (Without Shortcuts)

**Auto-download best quality:**
```bash
python3 ytdl.py "URL" -o ~/Downloads --best --cookies ~/cookies.txt
```

**List and select specific format:**
```bash
# Step 1: List formats
yt-dlp -F "URL" --cookies ~/cookies.txt

# Step 2: Download format (e.g., 271 for 2K)
python3 ytdl.py "URL" -o ~/Downloads -f 271 --cookies ~/cookies.txt
```

**Common format IDs:**
- 137: 1080p H.264 (plays in QuickTime)
- 248: 1080p VP9 (better quality)
- 271: 2K VP9 (best quality for most videos)
- 313: 4K VP9 (if available)

**Note**: VP9 formats need VLC player.

## Setting Up Cookies (Required)

YouTube blocks high quality without authentication. Export cookies:

**Chrome**: Install "Get cookies.txt LOCALLY" extension
**Firefox**: Install "cookies.txt" extension

1. Visit youtube.com (login optional)
2. Click extension → Export cookies
3. Save to `~/cookies.txt`

## Make Shortcuts Permanent

Add to your `~/.zshrc` or `~/.bashrc`:
```bash
source /path/to/ytdl/ytdl-setup.sh
```

Then restart terminal or run `source ~/.zshrc`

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
