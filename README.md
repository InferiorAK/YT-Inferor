<div align="center">

<img src="assets/icon.svg" width="120" height="120" alt="YT-Inferor Icon">

# YT-Inferor

**YouTube Media Downloader** • Clean Web UI • FFmpeg-aware Pipeline

[![Python](https://img.shields.io/badge/Python-3.8+-3776ab?style=flat-square&logo=python&logoColor=white)](https://www.python.org/)
[![Flask](https://img.shields.io/badge/Flask-2.3+-000000?style=flat-square&logo=flask&logoColor=white)](https://flask.palletsprojects.com/)
[![yt-dlp](https://img.shields.io/badge/yt--dlp-2026.3+-ff0000?style=flat-square&logo=youtube&logoColor=white)](https://github.com/yt-dlp/yt-dlp)
[![FFmpeg](https://img.shields.io/badge/FFmpeg-Optional%20(Recommended)-007808?style=flat-square&logo=ffmpeg&logoColor=white)](https://ffmpeg.org/)
[![License](https://img.shields.io/badge/License-MIT-green?style=flat-square)](LICENSE)

[![Views](https://komarev.com/ghpvc/?username=YT-Inferor&label=Repository%20Views&color=0e75b6&style=flat)](https://github.com/InferiorAK/YT-Inferor)
[![Stars](https://img.shields.io/github/stars/InferiorAK/YT-Inferor?style=flat-square&logo=github)](https://github.com/InferiorAK/YT-Inferor)
[![Forks](https://img.shields.io/github/forks/InferiorAK/YT-Inferor?style=flat-square&logo=github)](https://github.com/InferiorAK/YT-Inferor)

---

<h3>Turn any YouTube link into ready-to-download media in seconds.</h3>
<p><strong>YT-Inferor</strong> extracts all available source formats, lets users download <strong>Video</strong> (MP4-focused) or <strong>Audio only</strong> (MP3 / M4A / WAV) and uses an FFmpeg-aware backend to deliver reliable output across both FFmpeg-enabled and no-FFmpeg environments.</p>

---

### Connect with Me

[![Github](https://img.shields.io/badge/Github-InferiorAK-orange?style=for-the-badge&logo=github)](https://github.com/InferiorAK)
[![Facebook](https://img.shields.io/badge/Facebook-InferiorAK-blue?style=for-the-badge&logo=facebook)](https://www.facebook.com/InferiorAK)
[![Messenger](https://img.shields.io/badge/Chat-Messenger-blue?style=for-the-badge&logo=messenger)](https://m.me/InferiorAK)
[![Twitter](https://img.shields.io/badge/Twitter-InferiorAK-skyblue?style=for-the-badge&logo=twitter)](https://www.twitter.com/InferiorAK)
[![YouTube](https://img.shields.io/badge/YouTube-InferiorAK-red?style=for-the-badge&logo=youtube)](https://youtube.com/@InferiorAK)

**[Visit My Portfolio](https://inferiorak.integratedhawkers.com/)**

</div>

---

## Features

Core capabilities of the downloader UI and backend pipeline.

### Download Modes 🎬
- **Video** mode for video downloads
- **Audio only** mode for MP3 / M4A / WAV downloads

### Quality and Format Handling ⚙️
- Fetches all available video resolutions from source metadata
- FFmpeg-aware pipeline:
  - with FFmpeg: merged high-quality outputs + audio conversion
  - without FFmpeg: pre-combined-safe behavior (360p)
- Audio bitrate control from UI

### User Experience 🚀
- Browser progress modal stays visible until request completion
- Temporary-file workflow with automatic cleanup
- Helpful error messages for rate-limit and format availability issues

### Core Tooling & Architecture 🧩
- **Flask API layer**: clean route/controller separation in `app.py`
- **Core service modules** in `core/`:
  - `extract_service.py`: metadata extraction workflow
  - `download_service.py`: download + merge/conversion workflow
  - `format_builder.py`: unified format list generation for frontend
  - `platform.py`: OS + FFmpeg capability detection
  - `cache_store.py`: short-lived extract/download handoff cache
  - `windows_fallback.py` / `linux_fallback.py`: OS-specific no-FFmpeg selectors
- **yt-dlp engine**: source extraction + media download orchestration
- **FFmpeg integration**: required for best quality merges and codec conversions

---

## Requirements

Install these dependencies before running the project locally.

- Python 3.8+
- pip
- FFmpeg (recommended for best quality and required for some conversions/merges)

---

## Installation

Use the following steps to set up and run YT-Inferor.

### App setup

```bash
git clone https://github.com/InferiorAK/YT-Inferor.git
cd YT-Inferor
pip install -r requirements.txt
python3 app.py
```

Open in browser:
`http://localhost:5000`

### FFmpeg setup (recommended)

- **Windows**:
    ```bash
    winget install Gyan.FFmpeg
    ```
    ![FFmpeg Setup Windows](assets/4.%20FFmpeg%20Setup%20Windows.png)
    *Windows FFmpeg installation flow for high-quality merge/conversion support.*

- **Linux**:
    ```bash
    sudo apt install ffmpeg
    ```
- **macOS**:
    ```bash
    brew install ffmpeg
    ```

---

## Usage 🧭

Quick flow for fetching formats and downloading files.

1. Paste YouTube URL
2. Click **Fetch download links**
3. Select:
   - Mode (`Video` or `Audio only`)
   - Quality (for video)
   - Audio format + bitrate (for audio mode)
4. Click **Download**

---

## Temporary File Storage

All downloads are processed in temporary folders before being streamed to the browser.

Downloads are processed in OS temp directories, then streamed to the browser.

| OS | Temp location |
|---|---|
| Windows | `C:\Users\<User>\AppData\Local\Temp\` |
| Linux | `/tmp/` |
| macOS | `/var/folders/` (or `/tmp/`) |

---

## Project Structure

Current repository layout after refactor into `core/` services.

```text
YT-Inferor/
├── app.py
├── requirements.txt
├── README.md
├── clean.sh
├── core/
│   ├── __init__.py
│   ├── platform.py          # OS + FFmpeg detection
│   ├── cache_store.py       # extract/download short-lived cache
│   ├── format_builder.py    # format list generation
│   ├── extract_service.py   # extract route business logic
│   ├── download_service.py  # download route business logic
│   ├── windows_fallback.py  # Windows no-FFmpeg fallback selector
│   └── linux_fallback.py    # Linux no-FFmpeg fallback selector
├── templates/
│   └── index.html
├── static/
│   ├── style.css
│   └── favicon.svg
└── assets/
```

---

## Screenshots

UI and runtime views from the current build.

![User Interface](assets/1.%20User%20Interface.png)
*Clean UI with URL input, mode selector, quality filter and bitrate controls.*

![Download Options](assets/2.%20Download%20Options.png)
*Generated download list based on extracted video/audio formats.*

![Console Debug View](assets/3.%20Console%20Debug%20View.png)
*Backend logs showing extraction, temp path usage and final download details.*

---

<div align="center">

**YT-Inferor** — Fast, clean and reliable YouTube media downloads.

</div>
