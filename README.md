# 🧠 NeuraAI – RAG Knowledge Assistant

<p align="center">
  <strong>Your Knowledge. One Conversation Away.</strong>
</p>

<p align="center">
  An intelligent, AI-powered document assistant that transforms multiple PDF documents into an interactive knowledge base using Retrieval-Augmented Generation (RAG).
</p>

<p align="center">
  <img src="https://img.shields.io/badge/Python-3.10%2B-blue?logo=python" />
  <img src="https://img.shields.io/badge/Framework-Streamlit-FF4B4B?logo=streamlit" />
  <img src="https://img.shields.io/badge/LLM-Ollama-black?logo=ollama" />
  <img src="https://img.shields.io/badge/Architecture-RAG-purple" />
  <img src="https://img.shields.io/badge/Vector%20Database-ChromaDB-green" />
  <img src="https://img.shields.io/badge/Status-Active-success" />
</p>

---

## 📌 Overview

**NeuraAI – RAG Knowledge Assistant** is an AI-powered application designed to make document understanding faster, smarter, and more interactive.

Traditional document reading requires users to manually search through lengthy PDF files to find relevant information. NeuraAI addresses this challenge by combining Large Language Models (LLMs), semantic search, vector databases, and Retrieval-Augmented Generation.

Users can upload multiple PDF documents, build a searchable knowledge base, and ask questions in natural language. The system retrieves relevant information from the uploaded documents and generates context-aware responses using a locally running language model.

The application also provides access to retrieved source content, allowing users to inspect the information used to generate answers.

## ✨ Key Features

- **Multi-PDF Upload:** Upload and process multiple PDF documents.
- **Intelligent Document Indexing:** Extract, process, and organize document content for efficient retrieval.
- **Retrieval-Augmented Generation:** Generate answers using relevant information retrieved from uploaded documents.
- **Semantic Search:** Understand the meaning and context of questions rather than relying only on exact keyword matching.
- **AI-Powered Question Answering:** Ask questions naturally and receive context-aware responses.
- **Source Transparency:** Inspect retrieved documents, page numbers, and relevant content behind generated answers.
- **Local LLM Integration:** Use Ollama to run language models locally.
- **Interactive Chat Interface:** Communicate with your documents through a conversational interface.
- **Conversation Management:** Clear chat history and start a fresh conversation.
- **Modern UI:** Clean, dark-themed interface built with Streamlit.

## 🛠️ Technology Stack

| Technology | Purpose |
|---|---|
| Python | Core programming language |
| Streamlit | Interactive web application |
| LangChain | RAG pipeline orchestration |
| Ollama | Local Large Language Model execution |
| Llama 3.2 (3B) | Language generation |
| HuggingFace | Text embedding models |
| MiniLM | Semantic text embeddings |
| ChromaDB | Vector storage and similarity search |
| Sentence Transformers | Text representation |
| PyPDFLoader | PDF document processing |

## 🏗️ System Architecture

NeuraAI follows a Retrieval-Augmented Generation architecture consisting of two major stages: document indexing and question answering.

### 1. Document Processing and Indexing

1. User uploads one or more PDF documents.
2. The document loader extracts text from the PDFs.
3. Extracted text is divided into smaller, manageable chunks.
4. HuggingFace embedding models convert text chunks into numerical vector representations.
5. The generated embeddings are stored in ChromaDB.
6. The documents become searchable through semantic retrieval.

### 2. Question Answering and Retrieval

1. User submits a natural-language question.
2. The question is processed by the retrieval pipeline.
3. ChromaDB searches for semantically relevant document chunks.
4. Relevant context is passed to the language model.
5. Ollama generates an answer based on the retrieved information.
6. The generated response and retrieved sources are displayed in the Streamlit interface.

### Architecture Flow

```text
             USER
               |
               v
       Upload PDF Documents
               |
               v
        Document Loader
               |
               v
         Text Extraction
               |
               v
          Text Chunking
               |
               v
       HuggingFace Embeddings
               |
               v
           ChromaDB
        (Vector Storage)
               |
               |
        USER QUESTION
               |
               v
        Semantic Retrieval
               |
               v
       Relevant Document Chunks
               |
               v
       LangChain RAG Pipeline
               |
               v
         Ollama LLM
          (Llama 3.2)
               |
               v
       Context-Aware Response
               |
               v
       Streamlit Chat Interface
```

## 📂 Project Structure

```text
NeuraAI-RAG-Knowledge-Assistant/
│
├── app.py                  # Main Streamlit application
│
├── document_loader.py      # PDF document loading
│
├── text_chunker.py         # Text splitting and chunking
│
├── embedding_model.py      # HuggingFace embedding generation
│
├── vector_store.py         # ChromaDB vector storage
│
├── retriever.py            # Semantic document retrieval
│
├── rag_pipeline.py         # RAG question-answering pipeline
│
├── requirements.txt        # Project dependencies
│
├── test_embedding_raw.py   # Embedding testing
│
├── test_pdf_embedding.py   # PDF embedding testing
│
└── README.md               # Project documentation
```

**Note:** The application creates additional data directories during execution for uploaded documents and vector storage.

## ⚙️ Installation and Setup

Follow these steps to run NeuraAI on your local machine.

### Prerequisites

Make sure the following software is installed:

- Python
- Git
- Ollama
- A compatible Ollama language model

### Step 1: Clone the Repository

```bash
git clone https://github.com/23R01A05EZ/NeuraAI-RAG-Knowledge-Assistant-.git
```

Navigate to the project directory:

```bash
cd NeuraAI-RAG-Knowledge-Assistant-
```

### Step 2: Create a Virtual Environment

```bash
python -m venv venv
```

Activate the virtual environment.

**Windows:**

```bash
venv\Scripts\activate
```

**Linux / macOS:**

```bash
source venv/bin/activate
```

### Step 3: Install Dependencies

```bash
pip install -r requirements.txt
```

### Step 4: Install and Configure Ollama

Download Ollama from:

https://ollama.com/download

Pull the language model used by the application:

```bash
ollama pull llama3.2:3b
```

Ensure the Ollama service is running before launching the application.

### Step 5: Run the Application

```bash
streamlit run app.py
```

The application will be available at:

```text
http://localhost:8501
```

## 🚀 How to Use

1. Launch the NeuraAI application.
2. Open the PDF upload section in the sidebar.
3. Select one or more PDF documents.
4. Click **Index Uploaded PDFs**.
5. Wait until document indexing is completed.
6. Enter your question in the chat input.
7. Receive an AI-generated response based on your documents.
8. Expand **View Retrieved Sources** to inspect the supporting document content.
9. Clear the conversation whenever you want to start a new session.

### Example Questions

You can ask questions such as:

- Summarize the uploaded document.
- Explain the important concepts in simple language.
- What are the key findings discussed in this document?
- Identify the important topics covered in the PDF.
- Explain a specific topic mentioned in the uploaded documents.
- Compare two concepts discussed across the uploaded documents.

## 🎯 Applications

NeuraAI can be useful in several domains:

- **Education:** Understand textbooks, lecture notes, and academic materials.
- **Research:** Extract important information from research papers and publications.
- **Business:** Analyze reports, proposals, and business documentation.
- **Documentation:** Quickly retrieve information from technical manuals.
- **Knowledge Management:** Build searchable knowledge bases from multiple documents.
- **Self-Learning:** Learn complex topics through interactive document-based conversations.

## 🔮 Future Enhancements

Potential improvements to the project include:

- Support for additional document formats such as DOCX and TXT.
- Conversation memory and multi-turn contextual understanding.
- Improved document citation and source referencing.
- Advanced document comparison and summarization.
- User authentication and personalized workspaces.
- Cloud deployment and scalable document storage.
- Export AI-generated responses into PDF and DOCX formats.
- Support for multiple LLM providers.

## 🔐 Privacy and Data Handling

NeuraAI integrates with Ollama to support local language model execution. Uploaded documents are processed and indexed by the application.

The application is designed around local document processing and local inference. Actual privacy depends on the configured models, dependencies, and deployment environment.

Avoid uploading confidential documents to environments that have not been properly secured.

## 🤝 Contributing

Contributions, suggestions, and improvements are welcome!

1. Fork this repository.
2. Create a new branch.

```bash
git checkout -b feature/your-feature-name
```

3. Commit your changes.

```bash
git commit -m "Add: your feature description"
```

4. Push your branch.

```bash
git push origin feature/your-feature-name
```

5. Open a Pull Request.

## 👨‍💻 Developer

**Developed by:** 23R01A05EZ

**Project:** NeuraAI – RAG Knowledge Assistant

**GitHub:** [23R01A05EZ](https://github.com/23R01A05EZ)

## ⭐ Support

If you find this project useful or interesting, consider giving the repository a ⭐ on GitHub.

Your support and feedback are appreciated!

---

<p align="center">
  <strong>NeuraAI – Turning Documents into Knowledge Through AI.</strong>
</p>

## 🖥️ User Interface

NeuraAI features a modern, interactive, and user-friendly interface built with Streamlit. The interface allows users to upload PDF documents, interact with the AI assistant, ask questions, and explore relevant information retrieved from their knowledge base.

### 1. Home Dashboard

<!-- Replace with your screenshot -->
![NeuraAI Home Dashboard](assets/home-dashboard.png)

### 2. PDF Document Upload

Upload multiple PDF documents and create a searchable knowledge base.

<!-- Replace with your screenshot -->
![PDF Upload Interface](assets/pdf-upload.png)


### 3. AI Chat Interface

Ask questions about uploaded documents and receive intelligent, context-aware responses.

<!-- Replace with your screenshot -->
![AI Chat Interface](assets/ai-chat.png)

### 4. Retrieved Sources

Explore the relevant document content retrieved by the RAG pipeline to understand the information supporting the generated answers.

<!-- Replace with your screenshot -->
![Retrieved Sources](assets/retrieved-sources.png)

---

**Note:** The screenshots above are placeholders. Replace them with actual screenshots of your running application.
