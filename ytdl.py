#!/usr/bin/env python3
"""
YouTube Video Downloader
Downloads YouTube videos in the highest available quality.
"""

import sys
import argparse
from pathlib import Path
try:
    import yt_dlp
except ImportError:
    print("Error: yt-dlp is not installed.")
    print("Please install it using: pip install yt-dlp")
    sys.exit(1)


def download_video(url, output_path=None, audio_only=False, cookies_file=None, compatible=True):
    """
    Download a YouTube video in the highest quality.

    Args:
        url: YouTube video URL
        output_path: Directory to save the video (default: current directory)
        audio_only: Download audio only in best quality
        cookies_file: Path to cookies file (Netscape format)
        compatible: Download in format compatible with QuickTime/macOS (default: True)
    """
    if output_path is None:
        output_path = Path.cwd()
    else:
        output_path = Path(output_path)
        output_path.mkdir(parents=True, exist_ok=True)

    # Configure yt-dlp options
    ydl_opts = {
        'outtmpl': str(output_path / '%(title)s.%(ext)s'),
        'quiet': False,
        'no_warnings': False,
        # Anti-bot detection measures
        'user_agent': 'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/120.0.0.0 Safari/537.36',
        'extractor_args': {'youtube': {'player_client': ['android', 'web']}},
    }

    # Add cookies if provided
    if cookies_file:
        cookies_path = Path(cookies_file).expanduser()
        if cookies_path.exists():
            ydl_opts['cookiefile'] = str(cookies_path)
            print(f"Using cookies from: {cookies_path}")
        else:
            print(f"Warning: Cookies file not found at {cookies_path}")
            print("Proceeding without cookies...")

    if audio_only:
        # Best audio quality
        ydl_opts['format'] = 'bestaudio/best'
        ydl_opts['postprocessors'] = [{
            'key': 'FFmpegExtractAudio',
            'preferredcodec': 'mp3',
            'preferredquality': '320',
        }]
    else:
        # Best video + audio quality
        if compatible:
            # Prefer H.264 video (avc1) and AAC audio for QuickTime/macOS compatibility
            # Format selection priority: H.264 video + AAC audio, fallback to best available
            ydl_opts['format'] = (
                'bestvideo[vcodec^=avc1]+bestaudio[acodec^=mp4a]/bestvideo[ext=mp4]+bestaudio[ext=m4a]/'
                'bestvideo+bestaudio/best'
            )
            ydl_opts['merge_output_format'] = 'mp4'
            # Re-encode to H.264 if needed for maximum compatibility
            ydl_opts['postprocessors'] = [{
                'key': 'FFmpegVideoConvertor',
                'preferedformat': 'mp4',
            }]
        else:
            # Absolute best quality regardless of codec
            ydl_opts['format'] = 'bestvideo+bestaudio/best'
            ydl_opts['merge_output_format'] = 'mp4'

    try:
        with yt_dlp.YoutubeDL(ydl_opts) as ydl:
            print(f"\nFetching video information...")
            info = ydl.extract_info(url, download=False)
            print(f"Title: {info.get('title', 'Unknown')}")
            print(f"Duration: {info.get('duration', 0) // 60}:{info.get('duration', 0) % 60:02d}")
            print(f"Uploader: {info.get('uploader', 'Unknown')}")
            print(f"\nDownloading to: {output_path}")

            ydl.download([url])
            print("\n✓ Download completed successfully!")

    except yt_dlp.utils.DownloadError as e:
        error_msg = str(e)
        print(f"\n✗ Download error: {e}")

        # Check if it's a bot detection error
        if "Sign in to confirm" in error_msg or "not a bot" in error_msg:
            print("\n" + "=" * 60)
            print("YouTube is blocking automated downloads.")
            print("To fix this, use cookies from your browser:")
            print("\n1. Install a browser extension:")
            print("   Chrome: 'Get cookies.txt LOCALLY'")
            print("   Firefox: 'cookies.txt'")
            print("\n2. Visit youtube.com and make sure you're logged in")
            print("\n3. Use the extension to export cookies to a file")
            print("\n4. Run the script with --cookies:")
            print("   python3 ytdl.py URL --cookies ~/cookies.txt")
            print("=" * 60)

        sys.exit(1)
    except Exception as e:
        print(f"\n✗ Unexpected error: {e}")
        sys.exit(1)


def main():
    parser = argparse.ArgumentParser(
        description='Download YouTube videos in the highest quality',
        formatter_class=argparse.RawDescriptionHelpFormatter,
        epilog="""
Examples:
  %(prog)s https://www.youtube.com/watch?v=dQw4w9WgXcQ
  %(prog)s https://youtu.be/dQw4w9WgXcQ -o ~/Downloads
  %(prog)s https://www.youtube.com/watch?v=dQw4w9WgXcQ --audio-only
        """
    )

    parser.add_argument(
        'url',
        nargs='?',
        help='YouTube video URL'
    )

    parser.add_argument(
        '-o', '--output',
        dest='output_path',
        help='Output directory (default: current directory)'
    )

    parser.add_argument(
        '-a', '--audio-only',
        dest='audio_only',
        action='store_true',
        help='Download audio only in MP3 format (320kbps)'
    )

    parser.add_argument(
        '-c', '--cookies',
        dest='cookies_file',
        help='Path to cookies file (Netscape format) - helps bypass bot detection'
    )

    parser.add_argument(
        '--no-compat',
        dest='no_compat',
        action='store_true',
        help='Download in highest quality regardless of compatibility (may not play in QuickTime)'
    )

    args = parser.parse_args()

    # If no URL provided, prompt for it
    if not args.url:
        print("YouTube Video Downloader")
        print("=" * 50)
        url = input("Paste YouTube URL: ").strip()
        if not url:
            print("No URL provided. Exiting.")
            sys.exit(1)
    else:
        url = args.url

    # Validate URL
    if not ('youtube.com' in url or 'youtu.be' in url):
        print("Error: Please provide a valid YouTube URL")
        sys.exit(1)

    # Compatible mode is on by default unless --no-compat is specified
    compatible = not args.no_compat

    download_video(url, args.output_path, args.audio_only, args.cookies_file, compatible)


if __name__ == '__main__':
    main()
