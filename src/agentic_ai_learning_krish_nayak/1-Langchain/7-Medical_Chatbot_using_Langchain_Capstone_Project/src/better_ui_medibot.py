import os
import textwrap
from pathlib import Path
from dotenv import load_dotenv

import streamlit as st
from langchain_huggingface import HuggingFaceEmbeddings
from langchain_community.vectorstores import FAISS
from langchain_core.prompts import PromptTemplate
from langchain.chat_models import init_chat_model
from langchain_core.runnables import RunnablePassthrough
from langchain_core.output_parsers import StrOutputParser


# ============================================================
# Configuration
# ============================================================

load_dotenv()

groq_api_key = os.getenv("GROQ_API_KEY")

model = "groq:openai/gpt-oss-120b"

DB_FAISS_PATH = Path(
    r"D:\Tanmoy\Python_Projects_Self_learn\Agentic_AI_Learning_Krish_Nayak\src\agentic_ai_learning_krish_nayak\1-Langchain\7-Medical_Chatbot_using_Langchain_Capstone_Project\vectorstore_FAISS-DB"
)


# ============================================================
# Page Configuration
# ============================================================

st.set_page_config(
    page_title="MediBot",
    page_icon="🩺",
    layout="centered",
    initial_sidebar_state="expanded"
)


# ============================================================
# Custom CSS (Light Theme Locked & High Contrast)
# ============================================================

st.markdown(
    """
    <style>
    /* Main background */
    .stApp {
        background-color: #f8fafc !important;
    }

    /* Force all base text inside main app and sidebar to readable dark slate */
    .stApp, .stApp p, .stApp span, .stApp label, .stApp div {
        color: #1e293b;
    }

    /* Main content container */
    .block-container {
        max-width: 850px;
        padding-top: 2rem;
        padding-bottom: 6rem;
    }

    /* Header styling */
    .medibot-header {
        text-align: center;
        padding: 1.5rem 1rem 1rem 1rem;
    }

    .medibot-icon {
        font-size: 3rem;
        margin-bottom: 0.2rem;
    }

    .medibot-title {
        font-size: 2.3rem;
        font-weight: 700;
        margin-bottom: 0.2rem;
        color: #0f172a !important;
    }

    .medibot-subtitle {
        font-size: 1rem;
        color: #64748b !important;
        margin-bottom: 1.2rem;
    }

    /* Disclaimer box */
    .disclaimer {
        background-color: #fffbeb !important;
        border: 1px solid #fef3c7 !important;
        border-left: 4px solid #f59e0b !important;
        border-radius: 8px;
        padding: 0.9rem 1.2rem;
        margin: 1rem 0 1.5rem 0;
        color: #92400e !important;
        font-size: 0.88rem;
    }
    .disclaimer strong {
        color: #78350f !important;
    }

    /* Info welcome box */
    .info-box {
        background-color: #f0fdf4 !important;
        border: 1px solid #bbf7d0 !important;
        border-left: 4px solid #10b981 !important;
        border-radius: 8px;
        padding: 1rem 1.2rem;
        margin-bottom: 1.5rem;
        color: #166534 !important;
        font-size: 0.92rem;
    }

    /* Chat Messages */
    [data-testid="stChatMessage"] {
        border-radius: 10px;
        margin-bottom: 0.8rem;
        padding: 1rem 1.2rem;
        box-shadow: 0 1px 3px rgba(0, 0, 0, 0.05);
    }

    /* Ensure text inside chat messages remains dark */
    [data-testid="stChatMessage"] p, 
    [data-testid="stChatMessage"] li, 
    [data-testid="stChatMessage"] span {
        color: #1e293b !important;
    }

    /* Assistant message bubble background */
    [data-testid="stChatMessage"]:has([data-testid="chatAvatarIcon-assistant"]),
    [data-testid="stChatMessage"]:nth-child(even) {
        background-color: #ffffff !important;
        border: 1px solid #e2e8f0;
    }

    /* User message bubble background */
    [data-testid="stChatMessage"]:has([data-testid="chatAvatarIcon-user"]),
    [data-testid="stChatMessage"]:nth-child(odd) {
        background-color: #f1f5f9 !important;
        border: 1px solid #cbd5e1;
    }

    /* Sidebar Styling */
    section[data-testid="stSidebar"] {
        background-color: #f1f5f9 !important;
        border-right: 1px solid #e2e8f0;
    }

    section[data-testid="stSidebar"] * {
        color: #1e293b !important;
    }

    section[data-testid="stSidebar"] h2,
    section[data-testid="stSidebar"] h3 {
        color: #0f172a !important;
    }

    /* Example questions cards */
    .example-question {
        background-color: #ffffff !important;
        border: 1px solid #cbd5e1 !important;
        border-radius: 8px;
        padding: 0.75rem;
        margin-bottom: 0.6rem;
        font-size: 0.85rem;
        color: #334155 !important;
    }

    /* Footer */
    .footer {
        text-align: center;
        color: #64748b !important;
        font-size: 0.78rem;
        margin-top: 2.5rem;
        padding-bottom: 1.5rem;
    }
    </style>
    """,
    unsafe_allow_html=True
)


# ============================================================
# Vector Store
# ============================================================

@st.cache_resource
def get_vectorstore():
    embedding_model = HuggingFaceEmbeddings(
        model_name="BAAI/bge-small-en-v1.5"
    )
    db = FAISS.load_local(
        DB_FAISS_PATH,
        embedding_model,
        allow_dangerous_deserialization=True
    )
    return db


# ============================================================
# Prompt
# ============================================================

def set_custom_prompt(custom_prompt_template):
    return PromptTemplate(
        template=custom_prompt_template,
        input_variables=["context", "question"]
    )


# ============================================================
# LLM
# ============================================================

@st.cache_resource
def load_llm(model_name):
    return init_chat_model(
        model=model_name,
        temperature=0.2,
        max_retries=3,
        max_tokens=512
    )


# ============================================================
# Format Retrieved Documents
# ============================================================

def format_docs(docs):
    return "\n\n".join(doc.page_content for doc in docs)


# ============================================================
# Main Application
# ============================================================

def main():

    # --------------------------------------------------------
    # Header (dedented to prevent markdown code block rendering)
    # --------------------------------------------------------
    st.markdown(
        textwrap.dedent("""
            <div class="medibot-header">
                <div class="medibot-icon">🩺</div>
                <div class="medibot-title">MediBot</div>
                <div class="medibot-subtitle">AI-powered medical document assistant</div>
            </div>
        """),
        unsafe_allow_html=True
    )

    # --------------------------------------------------------
    # Disclaimer
    # --------------------------------------------------------
    st.markdown(
        textwrap.dedent("""
            <div class="disclaimer">
                <strong>⚠️ Important:</strong>
                MediBot provides information based on the medical documents
                available to it. It is not a substitute for professional
                medical advice, diagnosis, or treatment. Always consult a
                qualified healthcare professional for medical decisions.
            </div>
        """),
        unsafe_allow_html=True
    )

    # --------------------------------------------------------
    # Sidebar
    # --------------------------------------------------------
    with st.sidebar:
        st.markdown("## 🩺 MediBot")
        st.markdown("Ask questions about the medical information available in the knowledge base.")

        st.divider()
        st.markdown("### 💡 Example Questions")
        st.markdown(
            textwrap.dedent("""
                <div class="example-question">What are the symptoms of diabetes?</div>
                <div class="example-question">What are the common causes of hypertension?</div>
                <div class="example-question">What treatment options are mentioned?</div>
                <div class="example-question">What precautions should be taken?</div>
            """),
            unsafe_allow_html=True
        )

        st.divider()
        st.markdown("### 🔍 RAG Configuration")
        st.caption("• Vector database: FAISS")
        st.caption("• Embedding model: BGE-small-en-v1.5")
        st.caption("• Retrieved documents: Top 3")
        st.caption("• LLM: GPT-OSS-120B via Groq")

        st.divider()
        if st.button("🗑️ Clear Conversation", use_container_width=True):
            st.session_state.messages = []
            st.rerun()

    # --------------------------------------------------------
    # Session State
    # --------------------------------------------------------
    if "messages" not in st.session_state:
        st.session_state.messages = []

    # --------------------------------------------------------
    # Welcome Message
    # --------------------------------------------------------
    if len(st.session_state.messages) == 0:
        st.markdown(
            textwrap.dedent("""
                <div class="info-box">
                    👋 <strong>Welcome to MediBot!</strong><br><br>
                    Ask a question about the medical information in the knowledge base.
                    MediBot retrieves relevant information from the documents before generating an answer.
                </div>
            """),
            unsafe_allow_html=True
        )

    # --------------------------------------------------------
    # Display Chat History
    # --------------------------------------------------------
    for message in st.session_state.messages:
        with st.chat_message(message["role"]):
            st.markdown(message["content"])

    # --------------------------------------------------------
    # Chat Input & Logic
    # --------------------------------------------------------
    prompt = st.chat_input("Ask a medical question...")

    if prompt:
        with st.chat_message("user"):
            st.markdown(prompt)

        st.session_state.messages.append({"role": "user", "content": prompt})

        custom_prompt_template = """
        You are a medical question-answering assistant.
        Answer the user's question using only the information provided in the context.
        If the answer cannot be found in the context, say:
        "I don't know based on the provided information."
        Do not make up, assume, or add information that is not supported by the context.

        Context:
        {context}

        Question:
        {question}

        Start the answer immediately without small talk or unnecessary introduction.
        """

        try:
            vectorstore = get_vectorstore()
            if vectorstore is None:
                st.error("Failed to load the vector store.")
                return

            retriever = vectorstore.as_retriever(search_kwargs={"k": 3})
            prompt_template = set_custom_prompt(custom_prompt_template)
            llm_model = load_llm(model)

            rag_chain = (
                {
                    "context": retriever | format_docs,
                    "question": RunnablePassthrough()
                }
                | prompt_template
                | llm_model
                | StrOutputParser()
            )

            with st.chat_message("assistant"):
                with st.spinner("🔎 Searching medical documents..."):
                    response = rag_chain.invoke(prompt)
                st.markdown(response)

            st.session_state.messages.append({"role": "assistant", "content": response})

        except Exception as e:
            st.error(f"An error occurred: {str(e)}")

    # --------------------------------------------------------
    # Footer
    # --------------------------------------------------------
    st.markdown(
        textwrap.dedent("""
            <div class="footer">
                MediBot • Retrieval-Augmented Generation (RAG)
                <br>
                For informational purposes only
            </div>
        """),
        unsafe_allow_html=True
    )


if __name__ == "__main__":
    main()