from langchain_chroma import Chroma
from config import CHUNK_K, DATA_SOURCES, DB_DIR
from rag.ingest import ingest_pdf
from rag.embeddings import embeddings

import os

stores = {}

def is_db_ready(persist_dir: str) -> bool:
    if not os.path.exists(persist_dir):
        return False

    if len(os.listdir(persist_dir)) == 0:
        return False

    return True


def ensure_db(collection_name: str):
    persist_dir = f"db/{collection_name}"

    if not is_db_ready(persist_dir):
        if collection_name not in DATA_SOURCES:
            raise ValueError(f"No data source found for {collection_name}")

        pdf_path = DATA_SOURCES[collection_name]

        print(f"Auto-ingesting from {pdf_path}...")
        ingest_pdf(pdf_path, collection_name)


def get_retriever(collection_name):
    ensure_db(collection_name)

    if collection_name not in stores:
        stores[collection_name] = Chroma(
            persist_directory=f"{DB_DIR}/{collection_name}",
            embedding_function=embeddings
        )

    return stores[collection_name].as_retriever(
        search_kwargs={"k": CHUNK_K}
    )