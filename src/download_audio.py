"""Download the audio track of a YouTube video."""

from pathlib import Path

import yt_dlp


def download_audio(url: str, output_dir: str = "downloads") -> Path:
    """Download the best available audio stream and return its file path."""
    out = Path(output_dir)
    out.mkdir(parents=True, exist_ok=True)

    options = {
        "format": "bestaudio/best",              # pick the best audio quality
        "outtmpl": str(out / "%(id)s.%(ext)s"),  # file name = video id
        "noplaylist": True,                      # ignore playlist, take one video only
        "quiet": True,
    }

    with yt_dlp.YoutubeDL(options) as ydl:
        info = ydl.extract_info(url, download=True)
        file_path = Path(ydl.prepare_filename(info))

    return file_path


if __name__ == "__main__":
    video_url = input("Paste YouTube link: ").strip()
    audio_path = download_audio(video_url)
    print(f"Audio saved at: {audio_path}")