import os
from faster_whisper import WhisperModel
from pathlib import Path
from dotenv import load_dotenv

load_dotenv(Path(__file__).resolve().parent.parent / ".env")

MODEL_DIR = os.getenv("MODEL_DIR")
model = WhisperModel(
    MODEL_DIR,
    device="cuda",
    compute_type="float16"
)


def transcribe(path):

    segments, _ = model.transcribe(
        path,
        language="id"
    )

    text = ""

    for seg in segments:
        text += seg.text

    return text