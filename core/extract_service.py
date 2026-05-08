import yt_dlp

from core.cache_store import make_cache_key, put
from core.format_builder import build_formats_list
from core.platform import check_ffmpeg, get_os_type


def extract_payload(url: str) -> dict:
    os_type = get_os_type()
    ffmpeg_available = check_ffmpeg()
    windows_default_mode = (os_type == 'windows' and not ffmpeg_available)

    ydl_opts = {
        'quiet': False,
        'no_warnings': windows_default_mode,
        'extract_flat': False,
        'skip_download': True,
    }

    with yt_dlp.YoutubeDL(ydl_opts) as ydl:
        info = ydl.extract_info(url, download=False)

    cache_key = make_cache_key(info.get('id', 'video'))
    put(cache_key, url, info)

    return {
        'status': 'ok',
        'title': info.get('title', 'Download'),
        'duration': info.get('duration', 0),
        'formats': build_formats_list(info),
        'os_type': os_type,
        'ffmpeg_available': ffmpeg_available,
        'cache_key': cache_key,
    }
