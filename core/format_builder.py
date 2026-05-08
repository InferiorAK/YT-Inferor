from typing import Any


def build_formats_list(info: dict[str, Any]) -> list[dict[str, Any]]:
    formats_list: list[dict[str, Any]] = []
    all_heights = set()
    combined_by_height: dict[int, dict[str, str]] = {}

    if 'formats' in info:
        for fmt in info['formats']:
            height = fmt.get('height', 0) or 0
            if fmt.get('vcodec') != 'none' and height > 0:
                all_heights.add(height)

            if (
                fmt.get('vcodec') != 'none'
                and fmt.get('acodec') != 'none'
                and height > 0
            ):
                prev = combined_by_height.get(height)
                if prev is None or (fmt.get('ext') == 'mp4' and prev.get('ext') != 'mp4'):
                    combined_by_height[height] = {
                        'format_id': fmt['format_id'],
                        'ext': fmt.get('ext', ''),
                    }

    for height in sorted(all_heights, reverse=True):
        res_name = f"{height}p"
        if height in combined_by_height:
            formats_list.append({
                'type': 'video',
                'format': f'mp4 {res_name}',
                'id': combined_by_height[height]['format_id'],
                'resolution': res_name,
                'combined': True,
            })
        else:
            format_str = (
                f"bv[vcodec=avc1][height={height}]+ba[acodec=aac]/"
                f"bv[vcodec=h264][height={height}]+ba[acodec=aac]/"
                f"bv[ext=mp4][height={height}]+ba[ext=m4a]/"
                f"b[ext=mp4][height={height}]/"
                f"bv[height={height}]+ba"
            )
            formats_list.append({
                'type': 'video',
                'format': f'mp4 {res_name}',
                'id': format_str,
                'resolution': res_name,
                'combined': False,
            })

    for afmt in ['mp3', 'm4a', 'wav']:
        formats_list.append({
            'type': 'audio',
            'format': afmt.upper(),
            'id': afmt,
        })

    return formats_list
