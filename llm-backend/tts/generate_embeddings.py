import os
import torch
import librosa
from transformers import AutoModel, AutoProcessor
from safetensors.torch import save_file

MODEL_NAME = "marksverdhei/Qwen3-Voice-Embedding-12Hz-0.6B"
AUDIO_FILE = "input_audio.wav"
OUTPUT_DIR = "./voices"

os.makedirs(OUTPUT_DIR, exist_ok=True)

processor = AutoProcessor.from_pretrained(MODEL_NAME, trust_remote_code=True)
model = AutoModel.from_pretrained(MODEL_NAME, trust_remote_code=True)
model.eval()

audio, sr = librosa.load(AUDIO_FILE, sr=None, mono=True)

inputs = processor(audio, sampling_rate=sr)

with torch.no_grad():
    embedding = model(**inputs).last_hidden_state 
    embedding = embedding.squeeze()               

input_basename = os.path.splitext(os.path.basename(AUDIO_FILE))[0]
output_file = os.path.join(OUTPUT_DIR, f"{input_basename}.safetensors")

save_file({"speaker_embedding": embedding}, output_file)
print(f"Embedding saved to {output_file}")