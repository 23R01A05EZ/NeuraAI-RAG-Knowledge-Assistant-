import os
import hashlib
import streamlit as st

from rag_pipeline import ask_question
from vector_store import add_pdf_to_vector_store

# ---------------- PAGE CONFIG ----------------

st.set_page_config(
    page_title="Neura | AI Knowledge Assistant",
    page_icon="🧠",
    layout="wide",
    initial_sidebar_state="expanded"
)

# ---------------- CUSTOM CSS ----------------

st.markdown("""
<style>
@import url('https://fonts.googleapis.com/css2?family=Inter:wght@400;500;600;700;800&display=swap');

html, body, [class*="css"] {
    font-family: 'Inter', sans-serif;
}

.stApp {
    background: #0b0f19;
    color: #e5e7eb;
}

[data-testid="stSidebar"] {
    background: #111827;
    border-right: 1px solid #252d40;
}

[data-testid="stSidebar"] h1,
[data-testid="stSidebar"] h2,
[data-testid="stSidebar"] h3 {
    color: #f8fafc;
}

.main-title {
    font-size: 38px;
    font-weight: 800;
    color: #f8fafc;
    letter-spacing: -1.5px;
    margin-bottom: 5px;
}

.gradient-text {
    background: linear-gradient(90deg, #818cf8, #c084fc);
    -webkit-background-clip: text;
    -webkit-text-fill-color: transparent;
}

.subtitle {
    color: #9ca3af;
    font-size: 15px;
    margin-bottom: 25px;
}

.status-card {
    background: #151c2d;
    border: 1px solid #29334a;
    border-radius: 14px;
    padding: 16px;
    margin-bottom: 12px;
}

.status-title {
    color: #9ca3af;
    font-size: 12px;
    text-transform: uppercase;
    letter-spacing: 1px;
}

.status-value {
    color: #f8fafc;
    font-size: 17px;
    font-weight: 600;
    margin-top: 6px;
}

.welcome-card {
    background: linear-gradient(135deg, #171d32, #111827);
    border: 1px solid #303956;
    border-radius: 20px;
    padding: 28px;
    margin: 20px 0;
}

.welcome-card h2 {
    color: #f8fafc;
    font-size: 25px;
}

.welcome-card p {
    color: #a5b4fc;
}

div[data-testid="stChatMessage"] {
    background: #121827;
    border: 1px solid #242d40;
    border-radius: 16px;
    padding: 18px;
    margin-bottom: 15px;
}

div[data-testid="stChatInput"] {
    border: 1px solid #374151;
    border-radius: 15px;
}

.stButton > button {
    background: #171f32;
    color: #dbeafe;
    border: 1px solid #303956;
    border-radius: 12px;
    padding: 12px;
    transition: 0.2s;
}

.stButton > button:hover {
    background: #273454;
    color: white;
    border-color: #818cf8;
}

div[data-testid="stExpander"] {
    background: #111827;
    border: 1px solid #29334a;
    border-radius: 12px;
}

hr {
    border-color: #29334a;
}

footer {
    visibility: hidden;
}
</style>
""", unsafe_allow_html=True)


# ---------------- SESSION STATE ----------------

if "messages" not in st.session_state:
    st.session_state.messages = []

if "pending_question" not in st.session_state:
    st.session_state.pending_question = None


# ---------------- SIDEBAR ----------------

with st.sidebar:


    st.markdown("""
    <div style="font-size:28px;font-weight:800;color:#f8fafc;">
        🧠 Neura<span style="color:#818cf8;">AI</span>
    </div>
    <p style="color:#9ca3af;font-size:13px;">
        Intelligent Document Assistant
    </p>
    """, unsafe_allow_html=True)

    st.divider()
   
    st.subheader("📂 Upload PDF Documents")
   
    uploaded_pdfs = st.file_uploader(
           "Select PDF files",
           type=["pdf"],
           accept_multiple_files=True
       )
   
    if st.button(
       "🚀 Index Uploaded PDFs",use_container_width=True,key="index_uploaded_pdfs_button"):
   
           if not uploaded_pdfs:
               st.warning("Please upload at least one PDF.")
   
           else:
               os.makedirs("data/uploads", exist_ok=True)
   
               for pdf in uploaded_pdfs:
   
                   file_bytes = pdf.getvalue()
   
                   file_hash = hashlib.sha256(
                       file_bytes
                   ).hexdigest()
   
                   safe_name = os.path.basename(pdf.name)
   
                   file_path = os.path.join(
                       "data/uploads",
                       file_hash[:12] + "_" + safe_name
                   )
   
                   with open(file_path, "wb") as f:
                       f.write(file_bytes)
   
                   with st.spinner(f"Indexing {pdf.name}..."):
   
                       try:
                           chunks_added = add_pdf_to_vector_store(
                               file_path,
                               pdf.name
                           )
   
                           st.success(
                               f"{pdf.name} indexed successfully! "
                               f"{chunks_added} chunks added."
                           )
   
                       except Exception as e:
                           st.error(f"Failed to index {pdf.name}")
                           st.exception(e)
   
       
       
   
    st.divider()

    st.markdown("### ⚙️ System Overview")

    st.markdown("""
    <div class="status-card">
        <div class="status-title">Language Model</div>
        <div class="status-value">Llama 3.2 · 3B</div>
    </div>

    <div class="status-card">
        <div class="status-title">Embedding Model</div>
        <div class="status-value">MiniLM · 384D</div>
    </div>

    <div class="status-card">
        <div class="status-title">Vector Database</div>
        <div class="status-value">ChromaDB</div>
    </div>

    <div class="status-card">
        <div class="status-title">Architecture</div>
        <div class="status-value">Retrieval Augmented Generation</div>
    </div>
    """, unsafe_allow_html=True)

    st.divider()

    st.markdown("### ✨ Capabilities")

    st.markdown("""
    - Document-based question answering
    - Semantic search
    - Context-aware AI responses
    - Retrieved source inspection
    """)

    st.divider()

    if st.button("🗑️ Clear Conversation", use_container_width=True):
        st.session_state.messages = []
        st.session_state.pending_question = None
        st.rerun()

    st.caption("Built with Python · Streamlit · LangChain · Ollama")


# ---------------- MAIN HEADER ----------------

st.markdown("""
<div class="main-title">
    Your Knowledge.<br>
    <span class="gradient-text">One Conversation Away.</span>
</div>

<div class="subtitle">
    Ask questions about your documents and get intelligent,
    context-aware answers powered by local AI.
</div>
""", unsafe_allow_html=True)


# ---------------- WELCOME SCREEN ----------------

if not st.session_state.messages:

    st.markdown("""
    <div class="welcome-card">
        <h2>👋 Welcome to Neura AI</h2>
        <p>
            Your personal document intelligence assistant.
            Ask a question and I'll search your knowledge base
            to generate an answer using relevant information.
        </p>
    </div>
    """, unsafe_allow_html=True)

    st.markdown("### 💡 Try asking")

    col1, col2 = st.columns(2)

    with col1:
        if st.button(
            "📘 Explain a key concept",
            use_container_width=True
        ):
            st.session_state.pending_question = (
                "Explain the important concepts in the document."
            )

        if st.button(
            "📝 Summarize the document",
            use_container_width=True
        ):
            st.session_state.pending_question = (
                "Summarize the main topics covered in the document."
            )

    with col2:
        if st.button(
            "🎯 Find important topics",
            use_container_width=True
        ):
            st.session_state.pending_question = (
                "What are the most important topics in the document?"
            )

        if st.button(
            "🔍 Explain in simple words",
            use_container_width=True
        ):
            st.session_state.pending_question = (
                "Explain the main concepts in simple beginner-friendly language."
            )


# ---------------- DISPLAY CHAT HISTORY ----------------

for message in st.session_state.messages:

    with st.chat_message(message["role"]):

        st.markdown(message["content"])

        if message["role"] == "assistant" and message.get("sources"):

            with st.expander(
                f"📚 View Retrieved Sources ({len(message['sources'])})"
            ):

                for i, source in enumerate(message["sources"]):

                    st.markdown(f"### 📄 Source {i + 1}")

                    st.markdown(
                        f"**Document:** {source.metadata.get('source', 'Unknown PDF')}"
                    )

                    page = source.metadata.get("page", "Unknown")
                    if isinstance(page, int):
                        page = page + 1  # PyPDFLoader page metadata is usually zero-based

                    st.markdown(f"**Page:** {page}")

                    st.markdown("**Retrieved Content:**")
                    st.write(source.page_content)

                    st.divider()


# ---------------- USER INPUT ----------------

question = st.chat_input(
    "Ask anything about your documents..."
)

# Handle suggested question buttons
if st.session_state.pending_question:

    question = st.session_state.pending_question
    st.session_state.pending_question = None


# ---------------- RAG RESPONSE ----------------

if question:

    st.session_state.messages.append({
        "role": "user",
        "content": question
    })

    with st.chat_message("user"):
        st.markdown(question)

    with st.chat_message("assistant"):

        with st.spinner(
            "🔎 Searching your knowledge base and generating an answer..."
        ):

            try:

                answer, sources = ask_question(question)

                st.markdown(answer)

                if sources:

                    with st.expander(
                        f"📚 View Retrieved Sources ({len(sources)})"
                    ):

                        for i, source in enumerate(sources):

                            st.markdown(f"### 📄 Source {i + 1}")

                            st.markdown(
                                f"**Document:** {source.metadata.get('source', 'Unknown PDF')}"
                            )

                            page = source.metadata.get("page", "Unknown")
                            if isinstance(page, int):
                                page = page + 1  # PyPDFLoader page metadata is usually zero-based

                            st.markdown(f"**Page:** {page}")

                            st.markdown("**Retrieved Content:**")
                            st.write(source.page_content)

                            st.divider()

                st.session_state.messages.append({
                    "role": "assistant",
                    "content": answer,
                    "sources": sources
                })

            except Exception as e:

                st.error(
                    "Something went wrong while generating the answer."
                )

                st.exception(e)
