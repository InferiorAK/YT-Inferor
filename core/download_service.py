import os
import shutil
import tempfile

import yt_dlp

from core.cache_store import get_latest_for_url, get_valid
from core.linux_fallback import get_linux_no_ffmpeg_format
from core.platform import check_ffmpeg, get_os_type
from core.windows_fallback import get_windows_no_ffmpeg_format


def _is_simple_format_id(fmt: str) -> bool:
    return fmt.isdigit() or (len(fmt) < 10 and '+' not in fmt)


def _configure_audio_opts(ydl_opts: dict, fmt: str, bitrate: str, ffmpeg_available: bool) -> None:
    ydl_opts['format'] = 'bestaudio/best'
    if ffmpeg_available:
        ydl_opts['postprocessors'] = [{
            'key': 'FFmpegExtractAudio',
            'preferredcodec': fmt,
            'preferredquality': bitrate,
        }]
        print(f"[DEBUG] Audio conversion with FFmpeg: {fmt} @ {bitrate}kbps")
    else:
        print("[DEBUG] FFmpeg unavailable: using default bestaudio without conversion")


def _configure_video_opts(ydl_opts: dict, fmt: str, ffmpeg_available: bool, os_type: str) -> None:
    print(f"[DEBUG] Using format: {fmt}")
    if _is_simple_format_id(fmt):
        ydl_opts['format'] = fmt
        print(f"[DEBUG] Using pre-combined format ID: {fmt}")
        return

    if ffmpeg_available:
        ydl_opts['format'] = fmt
        print(f"[DEBUG] Using format string WITH FFmpeg: {fmt}")
        return

    if os_type == 'windows':
        ydl_opts['format'], debug_msg = get_windows_no_ffmpeg_format(fmt)
        print(f"[DEBUG] {debug_msg}")
        return

    ydl_opts['format'], debug_msg = get_linux_no_ffmpeg_format(fmt)
    print(f"[DEBUG] {debug_msg}")


def _pick_cached_info(cache_key: str, url: str):
    if cache_key:
        info = get_valid(cache_key, url)
        if info is not None:
            return info
    return get_latest_for_url(url)


def _mimetype_for_ext(ext: str) -> str:
    mimetype_map = {
        '.mp4': 'video/mp4',
        '.mp3': 'audio/mpeg',
        '.m4a': 'audio/mp4',
        '.wav': 'audio/wav',
        '.webm': 'video/webm',
    }
    return mimetype_map.get(ext, 'application/octet-stream')


def download_media(url: str, fmt: str, bitrate: str, cache_key: str):
    temp_dir = tempfile.mkdtemp()
    try:
        output_template = os.path.join(temp_dir, '%(title)s.%(ext)s')
        os_type = get_os_type()
        ffmpeg_available = check_ffmpeg()
        windows_default_mode = (os_type == 'windows' and not ffmpeg_available)

        ydl_opts = {
            'quiet': False,
            'no_warnings': windows_default_mode,
            'outtmpl': output_template,
            'http_headers': {
                'User-Agent': 'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/120.0.0.0 Safari/537.36',
                'Accept-Language': 'en-US,en;q=0.9',
                'Accept-Encoding': 'gzip, deflate',
                'DNT': '1',
            },
            'socket_timeout': 30,
        }
        if ffmpeg_available:
            ydl_opts['merge_output_format'] = 'mp4'
        if windows_default_mode:
            print("[DEBUG] Windows without FFmpeg: using default yt-dlp download path")

        if fmt in ['mp3', 'm4a', 'opus', 'ogg', 'wav']:
            _configure_audio_opts(ydl_opts, fmt, bitrate, ffmpeg_available)
        else:
            _configure_video_opts(ydl_opts, fmt, ffmpeg_available, os_type)

        cached_info = _pick_cached_info(cache_key, url)
        use_cached_info = cached_info is not None

        with yt_dlp.YoutubeDL(ydl_opts) as ydl:
            if use_cached_info:
                print("[DEBUG] Using cached info for download, skipping re-extraction")
                info = cached_info
                try:
                    info = ydl.process_ie_result(info, download=True)
                except yt_dlp.utils.DownloadError as cached_error:
                    cached_msg = str(cached_error)
                    if '403' in cached_msg or 'Forbidden' in cached_msg:
                        print("[DEBUG] Cached stream URL expired; falling back to fresh extraction")
                        info = ydl.extract_info(url, download=True)
                    else:
                        raise
            else:
                info = ydl.extract_info(url, download=True)

        actual_height = info.get('height', 'unknown')
        actual_format = info.get('format', 'unknown')
        print(f"[DEBUG] Downloaded format: {actual_format} - Resolution: {actual_height}p")

        output_files = [
            os.path.join(temp_dir, name)
            for name in os.listdir(temp_dir)
            if os.path.isfile(os.path.join(temp_dir, name))
        ]
        if not output_files:
            raise RuntimeError('Download failed - no output file')

        output_file = max(output_files, key=os.path.getctime)
        with open(output_file, 'rb') as f:
            file_data = f.read()

        ext = os.path.splitext(output_file)[1].lower()
        return {
            'file_data': file_data,
            'download_name': os.path.basename(output_file),
            'mimetype': _mimetype_for_ext(ext),
        }
    finally:
        if temp_dir and os.path.exists(temp_dir):
            try:
                shutil.rmtree(temp_dir)
            except Exception:
                pass
