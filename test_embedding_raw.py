from sentence_transformers import SentenceTransformer

model = SentenceTransformer("sentence-transformers/all-MiniLM-L6-v2")

texts = [
    "Operating systems manage computer resources.",
    "A process is a program in execution.",
    "Deadlocks occur when processes wait indefinitely."
]

vectors = model.encode(texts)

print("Embedding successful!")
print("Shape:", vectors.shape)
print("First vector:", vectors[0][:10])