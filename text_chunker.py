from langchain_text_splitters import RecursiveCharacterTextSplitter
from document_loader import load_document

def split_documents(documents):
    # Remove invalid Unicode surrogate characters
    for doc in documents:
        doc.page_content = "".join(
            char for char in doc.page_content
            if not 0xD800 <= ord(char) <= 0xDFFF
        )

    text_splitter = RecursiveCharacterTextSplitter(
        chunk_size=700,
        chunk_overlap=100
    )

    chunks = text_splitter.split_documents(documents)

    print("Total chunks created:", len(chunks))

    return chunks

   


if __name__ == "__main__":

    documents = load_document(
        "data/byte-of-python.pdf"
    )

    chunks = split_documents(documents)

    for i, chunk in enumerate(chunks[:3]):

        print("\nChunk", i + 1)
        print(chunk.page_content)
