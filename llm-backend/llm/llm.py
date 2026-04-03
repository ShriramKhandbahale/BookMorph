from langchain_ollama import OllamaLLM
from config import OLLAMA_MODEL

llm = OllamaLLM(
    model=OLLAMA_MODEL,
    temperature=0.7
)