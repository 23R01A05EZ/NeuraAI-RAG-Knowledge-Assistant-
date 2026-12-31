
from document_loader import load_document
from text_chunker import split_documents
from sentence_transformers import SentenceTransformer

documents = load_document("data/byte-of-python.pdf")
chunks = split_documents(documents)

model = SentenceTransformer(
    "sentence-transformers/all-MiniLM-L6-v2"
)

texts = [chunk.page_content for chunk in chunks]

print("Testing", len(texts), "chunks")


def test_batch(start, end):
    batch = texts[start:end]

    try:
        model.encode(batch, show_progress_bar=False)
        print(f"Chunks {start}-{end-1}: OK")

    except Exception as e:
        if end - start == 1:
            print("\nPROBLEM FOUND!")
            print("Chunk index:", start)
            print("Error:", e)
            print("Text content:")
            print(repr(texts[start]))
            return

        middle = (start + end) // 2

        test_batch(start, middle)
        test_batch(middle, end)


test_batch(0, len(texts))

print("\nDiagnostic completed.")
