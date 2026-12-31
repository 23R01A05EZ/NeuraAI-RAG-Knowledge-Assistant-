
from langchain_chroma import Chroma
from embedding_model import get_embedding_model

def get_retriever():

    embedding_model = get_embedding_model()

    db = Chroma(
        persist_directory="vector_db",
        embedding_function=embedding_model
    )

    retriever = db.as_retriever(
        search_kwargs={"k": 4}
    )

    return retriever


if __name__ == "__main__":

    retriever = get_retriever()

    question = "What is a list and tuple?"

    results = retriever.invoke(question)

    for result in results:

        print("\nRetrieved content:")
        print(result.page_content)

        print("\nSource:")
        print(result.metadata)
