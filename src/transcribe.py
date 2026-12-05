"""Transcribe an audio file to text using faster-whisper."""

from pathlib import Path

from faster_whisper import WhisperModel


def transcribe_audio(audio_path: str, model_size: str = "small") -> Path:
    """Transcribe an audio file and save the transcript as a .txt file."""
    # int8 keeps memory usage low and runs well on a normal laptop CPU 
    model = WhisperModel(model_size, device="cpu", compute_type="int8")

    # language=None lets the model auto-detect Hindi or English
    segments, info = model.transcribe(audio_path, language=None, vad_filter=True)
    print(f"Detected language: {info.language} (confidence {info.language_probability:.2f})")

    output_dir = Path("transcripts")
    output_dir.mkdir(parents=True, exist_ok=True)
    output_path = output_dir / f"{Path(audio_path).stem}.txt"

    with open(output_path, "w", encoding="utf-8") as file:
        for segment in segments:
            print(f"[{segment.start:.1f}s] {segment.text.strip()}")
            file.write(segment.text.strip() + "\n")

    return output_path


if __name__ == "__main__":
    path = input("Paste audio file path (example: downloads\\LjNEV2yYnjk.webm): ").strip()
    result = transcribe_audio(path)
    print(f"Transcript saved at: {result}")
