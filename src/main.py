"""Turn a YouTube video link into a text transcript in one step."""

from download_audio import download_audio
from transcribe import transcribe_audio


def main() -> None:
    """Ask for a YouTube link, download its audio, and transcribe it."""
    video_url = input("Paste YouTube link: ").strip()

    print("Step 1/2: Downloading audio...")
    audio_path = download_audio(video_url)

    print("Step 2/2: Transcribing audio (this can take a while for long videos)...")
    transcript_path = transcribe_audio(str(audio_path))

    print(f"Done. Transcript saved at: {transcript_path}")


if __name__ == "__main__":
    main()