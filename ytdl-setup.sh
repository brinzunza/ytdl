#!/bin/bash
# YouTube Downloader - Shell Aliases Setup
# Source this file to add convenient shortcuts

# Get the directory where this script is located
YTDL_DIR="$( cd "$( dirname "${BASH_SOURCE[0]}" )" && pwd )"

# Set default cookies path (change this to your cookies file location)
export YTDL_COOKIES="$HOME/cookies.txt"

# Shortcut to list formats
ytlist() {
    if [ -z "$1" ]; then
        echo "Usage: ytlist \"VIDEO_URL\""
        return 1
    fi
    echo "Listing available formats..."
    yt-dlp -F "$1" --cookies "$YTDL_COOKIES"
}

# Shortcut to download best quality automatically
ytbest() {
    if [ -z "$1" ]; then
        echo "Usage: ytbest \"VIDEO_URL\" [output_dir]"
        return 1
    fi
    local output="${2:-$HOME/Downloads}"
    echo "Downloading best quality to: $output"
    python3 "$YTDL_DIR/ytdl.py" "$1" -o "$output" --best --cookies "$YTDL_COOKIES"
}

# Shortcut to download specific format
ytget() {
    if [ -z "$1" ] || [ -z "$2" ]; then
        echo "Usage: ytget \"VIDEO_URL\" FORMAT_ID [output_dir]"
        echo "Example: ytget \"https://youtu.be/xxxxx\" 271"
        return 1
    fi
    local output="${3:-$HOME/Downloads}"
    echo "Downloading format $2 to: $output"
    python3 "$YTDL_DIR/ytdl.py" "$1" -o "$output" -f "$2" --cookies "$YTDL_COOKIES"
}

# Shortcut to download audio only
ytmp3() {
    if [ -z "$1" ]; then
        echo "Usage: ytmp3 \"VIDEO_URL\" [output_dir]"
        return 1
    fi
    local output="${2:-$HOME/Downloads}"
    echo "Downloading audio to: $output"
    python3 "$YTDL_DIR/ytdl.py" "$1" -o "$output" --audio-only --cookies "$YTDL_COOKIES"
}

echo "YouTube Downloader shortcuts loaded!"
echo ""
echo "Available commands:"
echo "  ytlist \"URL\"              - List all available formats"
echo "  ytbest \"URL\"              - Download best quality (auto)"
echo "  ytget \"URL\" FORMAT_ID     - Download specific format (e.g., ytget \"URL\" 271)"
echo "  ytmp3 \"URL\"               - Download audio only (MP3)"
echo ""
echo "Cookies location: $YTDL_COOKIES"
echo "Output directory: ~/Downloads (can be changed)"
