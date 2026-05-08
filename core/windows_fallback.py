def _extract_requested_height(fmt: str):
    if 'height=' not in fmt:
        return None
    try:
        return fmt.split('height=')[1].split(']')[0]
    except Exception:
        return None


def get_windows_no_ffmpeg_format(fmt: str):
    """Return yt-dlp format selector and debug message for Windows without FFmpeg."""
    requested_height = _extract_requested_height(fmt)
    if requested_height:
        selector = (
            f'b[height<={requested_height}][acodec!=none][vcodec!=none]/'
            'best[acodec!=none][vcodec!=none]/best'
        )
        msg = (
            f"Windows no-FFmpeg fallback: requested {requested_height}p, "
            f"using best progressive <= {requested_height}p"
        )
        return selector, msg

    return 'best[acodec!=none][vcodec!=none]/best', \
        "Windows no-FFmpeg fallback: using best progressive stream"
