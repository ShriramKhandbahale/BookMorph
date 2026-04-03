from langchain_huggingface import HuggingFaceEmbeddings
from config import EMBED_MODEL

embeddings = HuggingFaceEmbeddings(model_name=EMBED_MODEL)