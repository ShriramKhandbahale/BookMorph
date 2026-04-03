import os
from dotenv import load_dotenv

load_dotenv()

# Models
OLLAMA_MODEL = os.getenv("OLLAMA_MODEL", "qwen3:14b")
EMBED_MODEL = os.getenv("EMBED_MODEL", "all-MiniLM-L6-v2") 
QWEN_TTS_MODEL = os.getenv("QWEN_TTS_MODEL", "Qwen/Qwen3-TTS-12Hz-0.6B-Base")
QWEN_EMBED_MODEL = os.getenv("QWEN_EMBED_MODEL", "marksverdhei/Qwen3-Voice-Embedding-12Hz-0.6B")

# Retrieval
CHUNK_K = int(os.getenv("CHUNK_K", 3))

# Memory
MEMORY_WINDOW = int(os.getenv("MEMORY_WINDOW", 6))

# Chunking
CHUNK_SIZE = int(os.getenv("CHUNK_SIZE", 400))
CHUNK_OVERLAP = int(os.getenv("CHUNK_OVERLAP", 80))

# Paths
DATA_DIR = os.getenv("DATA_DIR", "data")
DB_DIR = os.getenv("DB_DIR", "db")
VOICE_DIR = os.getenv("VOICE_DIR", "voices")
AUDIO_DIR = os.getenv("AUDIO_DIR", "audio")

DATA_SOURCES = {
    "steve_jobs": f"{DATA_DIR}/Steve_Jobs_By_Walter_Isacson.pdf",
    "elon_musk": f"{DATA_DIR}/Elon_Musk_By_Walter_Isacson.pdf"
}