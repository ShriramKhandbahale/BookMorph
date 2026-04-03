from langchain_community.document_loaders import PyPDFLoader
from langchain_text_splitters import RecursiveCharacterTextSplitter
from langchain_community.vectorstores import Chroma
from rag.embeddings import embeddings
from config import DB_DIR
import os


def clean_text(text: str) -> str:
    text = text.replace("\n", " ")
    text = " ".join(text.split())
    return text


def load_and_clean(pdf_path):
    loader = PyPDFLoader(pdf_path)
    docs = loader.load()

    cleaned_docs = []
    for d in docs:
        text = clean_text(d.page_content)

        if len(text) < 50:
            continue

        d.page_content = text
        cleaned_docs.append(d)

    return cleaned_docs


def chunk_documents(documents):
    splitter = RecursiveCharacterTextSplitter(
        chunk_size=400,        
        chunk_overlap=80,      
        separators=["\n\n", "\n", ".", " ", ""]
    )

    return splitter.split_documents(documents)


def add_metadata(chunks, collection_name):
    for i, chunk in enumerate(chunks):
        chunk.metadata["source"] = collection_name
        chunk.metadata["chunk_id"] = i

    return chunks


def ingest_pdf(pdf_path, collection_name):
    print(f"Loading: {pdf_path}")

    docs = load_and_clean(pdf_path)

    print(f"Pages after cleaning: {len(docs)}")

    chunks = chunk_documents(docs)
    chunks = add_metadata(chunks, collection_name)

    print(f"Total chunks: {len(chunks)}")

    persist_dir = f"{DB_DIR}/{collection_name}"
    os.makedirs(persist_dir, exist_ok=True)

    db = Chroma(
        persist_directory=persist_dir,
        embedding_function=embeddings
    )

    print("Creating embeddings...")
    db.add_documents(chunks)

    print(f"Embeddings Stored in: {persist_dir}")