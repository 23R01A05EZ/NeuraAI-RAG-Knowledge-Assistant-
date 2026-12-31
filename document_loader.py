from langchain_community.document_loaders import PyPDFLoader

def load_document(file_path):

    loader = PyPDFLoader(file_path)

    documents = loader.load()

    print("Document loaded successfully!")
    print("Total pages:", len(documents))

    return documents


if __name__ == "__main__":

    documents = load_document(
        "data/byte-of-python.pdf"
    )

    print("\nFirst page content:\n")
    print(documents[0].page_content)
