def _extract_requested_height(fmt: str):
    if 'height=' not in fmt:
        return None
    try:
        return fmt.split('height=')[1].split(']')[0]
    except Exception:
        return None


def get_linux_no_ffmpeg_format(fmt: str):
    """Return yt-dlp format selector and debug message for Linux without FFmpeg."""
    requested_height = _extract_requested_height(fmt)
    if requested_height:
        return f'b[height={requested_height}]/best', \
            f"Linux no-FFmpeg fallback: requested {requested_height}p"

    return 'best', "Linux no-FFmpeg fallback: using best stream"
