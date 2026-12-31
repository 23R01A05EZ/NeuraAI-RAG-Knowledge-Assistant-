from langchain_huggingface import HuggingFaceEmbeddings

def get_embedding_model():

    model = HuggingFaceEmbeddings(
        model_name="sentence-transformers/all-MiniLM-L6-v2",
        model_kwargs={"device": "cpu"},
        encode_kwargs={"normalize_embeddings": True}
    )

    return model


if __name__ == "__main__":

    model = get_embedding_model()

    text = "An operating system manages computer resources."

    vector = model.embed_query(text)

    print("Embedding generated successfully!")
    print("Vector dimensions:", len(vector))
    print("First 10 values:", vector[:10])
