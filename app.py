"""
Flask YouTube Downloader Backend
Uses yt-dlp to fetch available formats and generate download links.
"""

from io import BytesIO

import yt_dlp
from flask import Flask, jsonify, render_template, request, send_file

from core.download_service import download_media
from core.extract_service import extract_payload

app = Flask(__name__)


@app.route('/')
def index():
    return render_template('index.html')


@app.route('/api/extract', methods=['POST'])
def extract():
    try:
        data = request.get_json()
        url = data.get('url', '').strip()
        if not url:
            return jsonify({'error': 'No URL provided'}), 400
        return jsonify(extract_payload(url))
    except yt_dlp.utils.DownloadError as e:
        error_msg = str(e)
        if 'Only images are available' in error_msg or 'bot' in error_msg.lower():
            return jsonify({
                'error': '🤖 YouTube detected automated access. Try waiting a few minutes or use a different video.',
                'code': 'YOUTUBE_BOT_DETECTED',
            }), 400
        return jsonify({'error': f'Failed to extract: {error_msg}', 'code': 'YOUTUBE_ERROR'}), 400
    except Exception as e:
        return jsonify({'error': f'Failed to extract info: {str(e)}'}), 400


@app.route('/api/download', methods=['GET', 'POST'])
def download():
    try:
        if request.method == 'POST':
            data = request.get_json()
            url = data.get('url', '').strip()
            fmt = data.get('format', '').strip()
            bitrate = data.get('bitrate', '128')
            mode = data.get('mode', 'video').strip()
            cache_key = data.get('cache_key', '').strip()
        else:
            url = request.args.get('url', '').strip()
            fmt = request.args.get('format', '').strip()
            bitrate = request.args.get('bitrate', '128')
            mode = request.args.get('mode', 'video').strip()
            cache_key = request.args.get('cache_key', '').strip()

        if not url or not fmt:
            return jsonify({'error': 'Missing URL or format'}), 400

        print(f"[DEBUG] Received params - URL: {url[:50]}... | Format: {fmt} | Mode: {mode} | Bitrate: {bitrate}")
        result = download_media(url=url, fmt=fmt, bitrate=bitrate, cache_key=cache_key)
        return send_file(
            BytesIO(result['file_data']),
            as_attachment=True,
            download_name=result['download_name'],
            mimetype=result['mimetype'],
        )
    except yt_dlp.utils.DownloadError as e:
        error_msg = str(e)
        if 'Requested format is not available' in error_msg:
            return jsonify({
                'error': '⏳ YouTube blocked this format. It may be temporarily rate-limited. Try: (1) waiting 5-10 minutes, (2) using a different video, or (3) selecting 360p pre-combined format.',
                'code': 'YOUTUBE_FORMAT_BLOCKED',
            }), 400
        if 'Only images are available' in error_msg or 'bot' in error_msg.lower():
            return jsonify({
                'error': '🤖 YouTube detected automated access. Please wait a few minutes and try again, or use a different video.',
                'code': 'YOUTUBE_BOT_DETECTED',
            }), 400
        return jsonify({'error': error_msg, 'code': 'YOUTUBE_ERROR'}), 400
    except Exception as e:
        error_msg = str(e)
        if 'ffmpeg' in error_msg.lower() or 'postprocessing' in error_msg.lower():
            return jsonify({
                'error': 'Audio conversion needs FFmpeg. Download from: https://ffmpeg.org/download.html',
                'code': 'FFMPEG_MISSING',
            }), 400
        return jsonify({'error': f'Error: {error_msg}'}), 400


@app.errorhandler(404)
def not_found(_e):
    return jsonify({'error': 'Not found'}), 404


@app.errorhandler(500)
def server_error(_e):
    return jsonify({'error': 'Server error'}), 500


if __name__ == '__main__':
    app.run(debug=True, host='0.0.0.0', port=5000)
