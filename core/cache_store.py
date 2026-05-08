import time
from typing import Any


FORMAT_INFO_CACHE: dict[str, dict[str, Any]] = {}
CACHE_TTL = 300  # 5 minutes


def make_cache_key(video_id: str) -> str:
    return f"{video_id}:{int(time.time() * 1000)}"


def put(cache_key: str, url: str, info: dict[str, Any]) -> None:
    FORMAT_INFO_CACHE[cache_key] = {
        'info': info,
        'url': url,
        'timestamp': time.time(),
    }


def get_valid(cache_key: str, url: str):
    entry = FORMAT_INFO_CACHE.get(cache_key)
    if not entry:
        return None
    if entry.get('url') != url:
        return None
    if time.time() - entry['timestamp'] >= CACHE_TTL:
        FORMAT_INFO_CACHE.pop(cache_key, None)
        return None
    return entry['info']


def get_latest_for_url(url: str):
    for entry in FORMAT_INFO_CACHE.values():
        if entry.get('url') == url and time.time() - entry['timestamp'] < CACHE_TTL:
            return entry['info']
    return None
