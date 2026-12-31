
from langchain_ollama import ChatOllama
from retriever import get_retriever

llm = ChatOllama(
    model="llama3.2:3b",
    temperature=0
)

retriever = get_retriever()

print("Starting RAG pipeline...")
def ask_question(question):

    documents = retriever.invoke(question)

    context = "\n\n".join(
        doc.page_content
        for doc in documents
    )

    prompt = f"""
    You are an AI knowledge assistant.

    Answer the user's question using only
    the information provided in the context.

    If the context does not contain the answer,
    say that you could not find the answer
    in the uploaded documents.

    Context:
    {context}

    Question:
    {question}

    Answer:
    """

    response = llm.invoke(prompt)

    return response.content, documents


if __name__ == "__main__":

    question = input("Ask a question: ")

    answer, sources = ask_question(question)

    print("\nAI Answer:")
    print(answer)

    print("\nSources:")

    for source in sources:

        print(source.metadata)
