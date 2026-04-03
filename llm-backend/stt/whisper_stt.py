import whisper
import torch

MODEL_NAME = "small"

device = "cuda" if torch.cuda.is_available() else "cpu"
model = whisper.load_model(MODEL_NAME, device=device)


def transcribe(audio_path: str) -> str:
    try:
        result = model.transcribe(
            audio_path,
            fp16=(device == "cuda"),  
            language="en",            
        )

        text = result.get("text", "").strip()

        return text

    except Exception as e:
        print("whisper transcription error:", e)
        return ""