import torch
import soundfile as sf
import os
import uuid

from safetensors.torch import load_file
from qwen_tts import Qwen3TTSModel
from config import AUDIO_DIR, QWEN_TTS_MODEL

model = Qwen3TTSModel.from_pretrained(
    QWEN_TTS_MODEL,
    device_map="cpu",
    dtype=torch.float32,
    attn_implementation="eager"
)

torch.set_num_threads(6)

os.makedirs(AUDIO_DIR, exist_ok=True)

embedding_cache = {}

def load_embedding(agent_name: str):
    if agent_name in embedding_cache:
        return embedding_cache[agent_name]

    path = f"tts/voices/{agent_name}.safetensors"

    embedding = load_file(path)["speaker_embedding"]

    if embedding.dim() == 1:
        embedding = embedding.unsqueeze(0)

    embedding_cache[agent_name] = embedding
    return embedding


def generate_audio(text: str, agent_name: str) -> str:
    embedding = load_embedding(agent_name)

    wavs, sr = model.generate_voice_clone(
        text=text,
        language="English",
        voice_clone_prompt={
            "ref_code": [None],
            "ref_spk_embedding": embedding,
            "x_vector_only_mode": [True],
            "icl_mode": [False],
            "ref_text": [None],
        }
    )

    filename = f"{agent_name}_{uuid.uuid4()}.wav"
    path = os.path.join(AUDIO_DIR, filename)

    sf.write(path, wavs[0], sr)

    return path