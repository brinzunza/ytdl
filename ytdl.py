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


def list_formats(url, cookies_file=None):
    """
    List all available formats for a video.

    Args:
        url: YouTube video URL
        cookies_file: Path to cookies file (Netscape format)
    """
    ydl_opts = {
        'quiet': True,
        'user_agent': 'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/120.0.0.0 Safari/537.36',
    }

    if cookies_file:
        cookies_path = Path(cookies_file).expanduser()
        if cookies_path.exists():
            ydl_opts['cookiefile'] = str(cookies_path)
            # When using cookies, don't specify player_client - let yt-dlp auto-detect
            # This gives it the best chance to work with authentication
        else:
            # No cookies, try android and web
            ydl_opts['extractor_args'] = {'youtube': {'player_client': ['android', 'web']}}
    else:
        # No cookies, try android and web
        ydl_opts['extractor_args'] = {'youtube': {'player_client': ['android', 'web']}}

    try:
        with yt_dlp.YoutubeDL(ydl_opts) as ydl:
            info = ydl.extract_info(url, download=False)

            print(f"\n{'='*80}")
            print(f"Title: {info.get('title', 'Unknown')}")
            print(f"Uploader: {info.get('uploader', 'Unknown')}")
            print(f"{'='*80}\n")

            formats = info.get('formats', [])

            if not formats:
                print("No formats found! This might be a problem with yt-dlp or the video.")
                return

            print(f"Total formats available: {len(formats)}\n")

            # Show all formats in a detailed table
            print("ALL AVAILABLE FORMATS:")
            print(f"{'ID':<8} {'Extension':<8} {'Resolution':<12} {'FPS':<6} {'VCodec':<15} {'ACodec':<15} {'Size':<10}")
            print("-" * 100)

            for f in formats:
                format_id = f.get('format_id', 'N/A')
                ext = f.get('ext', 'N/A')

                # Resolution
                width = f.get('width')
                height = f.get('height')
                if width and height:
                    resolution = f"{width}x{height}"
                elif height:
                    resolution = f"?x{height}"
                else:
                    resolution = "audio only" if f.get('vcodec') == 'none' else 'N/A'

                fps = f"{f.get('fps', '-')}"
                vcodec = f.get('vcodec', 'N/A')
                if vcodec and len(vcodec) > 15:
                    vcodec = vcodec[:12] + '...'

                acodec = f.get('acodec', 'N/A')
                if acodec and len(acodec) > 15:
                    acodec = acodec[:12] + '...'

                # File size
                filesize = f.get('filesize') or f.get('filesize_approx')
                if filesize:
                    size_mb = filesize / (1024 * 1024)
                    size = f"{size_mb:.1f}MB"
                else:
                    size = 'N/A'

                print(f"{format_id:<8} {ext:<8} {resolution:<12} {fps:<6} {vcodec:<15} {acodec:<15} {size:<10}")

            # Also show best available
            print("\n" + "="*100)
            print("BEST AVAILABLE:")
            # Find best video resolution
            video_heights = [f.get('height', 0) for f in formats if f.get('height')]
            if video_heights:
                max_height = max(video_heights)
                print(f"Highest resolution: {max_height}p")

            # Find formats with highest resolution
            best_formats = [f for f in formats if f.get('height') == max_height]
            if best_formats:
                print("Formats with highest resolution:")
                for f in best_formats:
                    print(f"  - Format {f.get('format_id')}: {f.get('width')}x{f.get('height')} ({f.get('vcodec', 'N/A')})")
            print("="*100)


    except Exception as e:
        print(f"Error listing formats: {e}")
        sys.exit(1)


def download_video(url, output_path=None, audio_only=False, cookies_file=None, compatible=True, format_id=None):
    """
    Download a YouTube video in the highest quality.

    Args:
        url: YouTube video URL
        output_path: Directory to save the video (default: current directory)
        audio_only: Download audio only in best quality
        cookies_file: Path to cookies file (Netscape format)
        compatible: Download in format compatible with QuickTime/macOS (default: True)
        format_id: Specific format ID to download (e.g., '271' for 2K)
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
    }

    # Add cookies if provided
    if cookies_file:
        cookies_path = Path(cookies_file).expanduser()
        if cookies_path.exists():
            ydl_opts['cookiefile'] = str(cookies_path)
            # When using cookies, don't specify player_client - let yt-dlp auto-detect
            # This gives it the best chance to work with authentication
            print(f"Using cookies from: {cookies_path}")
        else:
            print(f"Warning: Cookies file not found at {cookies_path}")
            print("Proceeding without cookies...")
            ydl_opts['extractor_args'] = {'youtube': {'player_client': ['android', 'web']}}
    else:
        # No cookies, try android and web clients
        ydl_opts['extractor_args'] = {'youtube': {'player_client': ['android', 'web']}}

    if format_id:
        # Use specific format ID
        ydl_opts['format'] = f'{format_id}+bestaudio/best'
        ydl_opts['merge_output_format'] = 'mp4'
        print(f"Using custom format: {format_id}")
    elif audio_only:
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

            # Show what format will be downloaded
            if not audio_only:
                requested_formats = info.get('requested_formats', [])
                if requested_formats:
                    for fmt in requested_formats:
                        if fmt.get('vcodec') and fmt.get('vcodec') != 'none':
                            res = f"{fmt.get('width', '?')}x{fmt.get('height', '?')}"
                            vcodec = fmt.get('vcodec', 'unknown').split('.')[0]
                            fps = fmt.get('fps', '?')
                            print(f"Video: {res} @ {fps}fps ({vcodec})")
                        if fmt.get('acodec') and fmt.get('acodec') != 'none':
                            acodec = fmt.get('acodec', 'unknown').split('.')[0]
                            abr = fmt.get('abr', '?')
                            print(f"Audio: {acodec} @ {abr}kbps")
                elif info.get('resolution'):
                    print(f"Quality: {info.get('resolution')}")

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

    parser.add_argument(
        '--best',
        dest='auto_best',
        action='store_true',
        help='Automatically download the highest quality VP9 format available (2K/4K)'
    )

    parser.add_argument(
        '-l', '--list-formats',
        dest='list_formats',
        action='store_true',
        help='List all available formats without downloading'
    )

    parser.add_argument(
        '-f', '--format',
        dest='format_id',
        help='Specific format ID to download (use -l to see available formats)'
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

    # If list-formats flag is set, just list formats and exit
    if args.list_formats:
        list_formats(url, args.cookies_file)
        return

    # Handle --best flag (auto-select highest quality VP9)
    format_id = args.format_id
    if args.auto_best:
        # Use format selector for best VP9 video
        format_id = 'bestvideo[vcodec^=vp9]'
        print("Auto-selecting highest quality VP9 format...")

    # Compatible mode is on by default unless --no-compat is specified
    compatible = not args.no_compat

    download_video(url, args.output_path, args.audio_only, args.cookies_file, compatible, format_id)


if __name__ == '__main__':
    main()
