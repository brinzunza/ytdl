# YouTube Downloader (ytdl)

A simple command-line tool to download YouTube videos in the highest available quality.

## Features

- Downloads videos in the best available quality (video + audio merged)
- Audio-only download option (MP3 320kbps)
- Interactive mode - just run the script and paste the URL
- Command-line arguments for automation
- Shows video information before downloading

## Installation

1. Make sure you have Python 3.6+ installed:
```bash
python3 --version
```

2. Install dependencies:
```bash
pip install -r requirements.txt
```

3. Make the script executable (optional):
```bash
chmod +x ytdl.py
```

## Usage

### Interactive Mode
Simply run the script and paste your YouTube URL when prompted:
```bash
python3 ytdl.py
```

### Command-Line Mode
Provide the URL directly:
```bash
python3 ytdl.py https://www.youtube.com/watch?v=VIDEO_ID
```

### Download to Specific Directory
```bash
python3 ytdl.py https://www.youtube.com/watch?v=VIDEO_ID -o ~/Downloads
```

### Audio-Only Download
Download just the audio in MP3 format (320kbps):
```bash
python3 ytdl.py https://www.youtube.com/watch?v=VIDEO_ID --audio-only
```

## Options

- `-o, --output`: Specify output directory (default: current directory)
- `-a, --audio-only`: Download audio only in MP3 format (320kbps)
- `-c, --cookies`: Path to cookies file - helps bypass YouTube bot detection
- `-h, --help`: Show help message

## Examples

```bash
# Download video to current directory
python3 ytdl.py https://www.youtube.com/watch?v=dQw4w9WgXcQ

# Download to specific folder
python3 ytdl.py https://youtu.be/dQw4w9WgXcQ -o ~/Videos

# Download audio only
python3 ytdl.py https://www.youtube.com/watch?v=dQw4w9WgXcQ -a

# With cookies to bypass bot detection
python3 ytdl.py https://www.youtube.com/watch?v=dQw4w9WgXcQ -c ~/cookies.txt

# Interactive mode
python3 ytdl.py
```

## Notes

- The script automatically downloads the best video and audio streams and merges them
- For audio-only downloads, FFmpeg is required (yt-dlp will prompt you to install it if needed)
- Downloaded files are saved with the video title as the filename

## Troubleshooting

### "Sign in to confirm you're not a bot" Error

YouTube sometimes blocks automated downloads with bot detection. To fix this, use cookies from your browser:

**Step 1: Install a browser extension to export cookies**
- **Chrome**: Install "Get cookies.txt LOCALLY" extension
- **Firefox**: Install "cookies.txt" extension

**Step 2: Export cookies**
1. Visit [youtube.com](https://youtube.com) in your browser
2. Make sure you're logged in (optional but recommended)
3. Click the extension icon and export cookies
4. Save the file (e.g., `~/cookies.txt`)

**Step 3: Use cookies with the script**
```bash
python3 ytdl.py https://www.youtube.com/watch?v=VIDEO_ID --cookies ~/cookies.txt
```

### Other Issues

If you get an error about yt-dlp not being installed:
```bash
pip install yt-dlp
```

If FFmpeg is not installed (needed for audio extraction):
- macOS: `brew install ffmpeg`
- Ubuntu/Debian: `sudo apt install ffmpeg`
- Windows: Download from https://ffmpeg.org/
