
from document_loader import load_document
from text_chunker import split_documents
from embedding_model import get_embedding_model

from langchain_community.vectorstores import Chroma

import os
import hashlib

# Persistent database location
PERSIST_DIRECTORY = "vector_db"


def get_vector_store():

    embedding_model = get_embedding_model()

    db = Chroma(
        persist_directory=PERSIST_DIRECTORY,
        embedding_function=embedding_model
    )

    return db


def add_pdf_to_vector_store(file_path, source_name):

    print(f"Processing PDF: {source_name}")

    # Load PDF
    documents = load_document(file_path)

    # Clean invalid Unicode characters
    for doc in documents:
        doc.page_content = "".join(
            char for char in doc.page_content
            if not 0xD800 <= ord(char) <= 0xDFFF
        )

    # Split document into chunks
    chunks = split_documents(documents)

    # Add source information to each chunk
    for chunk in chunks:
        chunk.metadata["source"] = source_name

    # Open existing persistent database
    db = get_vector_store()

    # Generate embeddings and save chunks
    db.add_documents(chunks)

    print(f"Successfully indexed: {source_name}")
    print(f"Chunks added: {len(chunks)}")

    return len(chunks)


if __name__ == "__main__":

    db = get_vector_store()

    print("Chroma vector database connected successfully!")
