import streamlit as st
import os
import shutil
from pathlib import Path
from datetime import datetime

# ── Page config ────────────────────────────────────────────────────────────────
st.set_page_config(
    page_title="Document Chat",
    page_icon=None,
    layout="wide",
    initial_sidebar_state="expanded",
)

# ── Constants ──────────────────────────────────────────────────────────────────
UPLOAD_DIR = Path("data/uploaded_data")
UPLOAD_DIR.mkdir(parents=True,exist_ok=True)

# ── Custom CSS ─────────────────────────────────────────────────────────────────
st.markdown("""
<style>
@import url('https://fonts.googleapis.com/css2?family=Inter:wght@300;400;500;600&family=JetBrains+Mono:wght@400;500&display=swap');

/* ── Reset & base ── */
html, body, [class*="css"] {
    font-family: 'Inter', sans-serif;
}

.stApp {
    background-color: #F7F7F5;
}

/* ── Sidebar ── */
[data-testid="stSidebar"] {
    background-color: #FFFFFF;
    border-right: 1px solid #E8E8E4;
}

[data-testid="stSidebar"] .block-container {
    padding: 2rem 1.5rem;
}

/* ── Sidebar title ── */
.sidebar-title {
    font-size: 0.7rem;
    font-weight: 600;
    letter-spacing: 0.12em;
    text-transform: uppercase;
    color: #999;
    margin-bottom: 1.5rem;
    padding-bottom: 0.75rem;
    border-bottom: 1px solid #E8E8E4;
}

/* ── Document card ── */
.doc-card {
    background: #F7F7F5;
    border: 1px solid #E8E8E4;
    border-radius: 6px;
    padding: 0.65rem 0.85rem;
    margin-bottom: 0.5rem;
    display: flex;
    flex-direction: column;
    gap: 2px;
}

.doc-name {
    font-size: 0.82rem;
    font-weight: 500;
    color: #1A1A1A;
    word-break: break-word;
    line-height: 1.4;
}

.doc-meta {
    font-size: 0.72rem;
    color: #999;
    font-family: 'JetBrains Mono', monospace;
}

/* ── Upload area ── */
[data-testid="stFileUploader"] {
    border: 1.5px dashed #D4D4CE !important;
    border-radius: 8px !important;
    background: #FAFAF8 !important;
    padding: 0.5rem !important;
}

[data-testid="stFileUploader"] label {
    font-size: 0.8rem !important;
    color: #666 !important;
}

/* ── Main area ── */
.main-header {
    padding: 2.5rem 0 1.5rem 0;
    border-bottom: 1px solid #E8E8E4;
    margin-bottom: 2rem;
}

.main-title {
    font-size: 1.5rem;
    font-weight: 600;
    color: #1A1A1A;
    letter-spacing: -0.02em;
    margin: 0;
}

.main-subtitle {
    font-size: 0.85rem;
    color: #888;
    margin-top: 0.3rem;
    font-weight: 400;
}

/* ── Chat messages ── */
.message-wrap {
    display: flex;
    flex-direction: column;
    gap: 1.25rem;
    padding-bottom: 1rem;
}

.message-user {
    display: flex;
    justify-content: flex-end;
}

.message-assistant {
    display: flex;
    justify-content: flex-start;
}

.bubble-user {
    background: #1A1A1A;
    color: #FFFFFF;
    border-radius: 16px 16px 4px 16px;
    padding: 0.75rem 1rem;
    max-width: 72%;
    font-size: 0.88rem;
    line-height: 1.6;
    font-weight: 400;
}

.bubble-assistant {
    background: #FFFFFF;
    color: #1A1A1A;
    border-radius: 16px 16px 16px 4px;
    padding: 0.75rem 1rem;
    max-width: 72%;
    font-size: 0.88rem;
    line-height: 1.6;
    border: 1px solid #E8E8E4;
}

/* ── Source citation ── */
.source-tag {
    display: inline-block;
    font-size: 0.7rem;
    font-family: 'JetBrains Mono', monospace;
    color: #888;
    background: #F0F0EE;
    border-radius: 4px;
    padding: 2px 6px;
    margin-top: 0.5rem;
}

/* ── Input box ── */
.stTextInput > div > div > input {
    background: #FFFFFF !important;
    border: 1.5px solid #E0E0DB !important;
    border-radius: 8px !important;
    font-family: 'Inter', sans-serif !important;
    font-size: 0.88rem !important;
    color: #1A1A1A !important;
    padding: 0.65rem 1rem !important;
    box-shadow: none !important;
    transition: border-color 0.15s ease !important;
}

.stTextInput > div > div > input:focus {
    border-color: #1A1A1A !important;
    box-shadow: none !important;
}

.stTextInput > div > div > input::placeholder {
    color: #B0B0AA !important;
}

/* ── Buttons ── */
.stButton > button {
    background: #1A1A1A !important;
    color: #FFFFFF !important;
    border: none !important;
    border-radius: 8px !important;
    font-family: 'Inter', sans-serif !important;
    font-size: 0.82rem !important;
    font-weight: 500 !important;
    padding: 0.55rem 1.25rem !important;
    letter-spacing: 0.01em !important;
    transition: background 0.15s ease !important;
    cursor: pointer !important;
}

.stButton > button:hover {
    background: #333333 !important;
}

/* ── Secondary / ghost button ── */
.btn-ghost > button {
    background: transparent !important;
    color: #666 !important;
    border: 1px solid #D4D4CE !important;
}

.btn-ghost > button:hover {
    background: #F0F0EE !important;
    color: #1A1A1A !important;
}

/* ── Status badge ── */
.status-ok {
    display: inline-block;
    font-size: 0.72rem;
    font-weight: 500;
    color: #3A7D44;
    background: #EAF4EC;
    border-radius: 4px;
    padding: 2px 8px;
    margin-bottom: 1rem;
    letter-spacing: 0.03em;
}

.status-empty {
    font-size: 0.78rem;
    color: #AAA;
    text-align: center;
    padding: 2rem 0;
    line-height: 1.7;
}

/* ── Divider ── */
hr {
    border: none;
    border-top: 1px solid #E8E8E4;
    margin: 1rem 0;
}

/* ── Scrollable chat ── */
.chat-scroll {
    max-height: 520px;
    overflow-y: auto;
    padding-right: 4px;
}

/* ── Hide Streamlit chrome ── */
#MainMenu, footer, header { visibility: hidden; }
[data-testid="stToolbar"] { display: none; }
</style>
""", unsafe_allow_html=True)


# ── Session state ──────────────────────────────────────────────────────────────
if "messages" not in st.session_state:
    st.session_state.messages = []
if "documents" not in st.session_state:
    # Load already-stored docs on startup
    st.session_state.documents = [
        {"name": f.name, "size": f.stat().st_size, "added": datetime.fromtimestamp(f.stat().st_mtime)}
        for f in sorted(UPLOAD_DIR.glob("*.pdf"), key=lambda x: x.stat().st_mtime, reverse=True)
    ]


# ── Helpers ───────────────────────────────────────────────────────────────────
def format_size(bytes_: int) -> str:
    if bytes_ < 1024:
        return f"{bytes_} B"
    elif bytes_ < 1024 ** 2:
        return f"{bytes_ / 1024:.1f} KB"
    else:
        return f"{bytes_ / 1024**2:.1f} MB"


def save_pdf(uploaded_file) -> Path:
    dest = UPLOAD_DIR / uploaded_file.name
    with open(dest, "wb") as f:
        f.write(uploaded_file.getbuffer())
    return dest


def rag_response(query: str, documents: list) -> str:
    """
    Stub — replace this function body with your actual RAG pipeline.
    It receives the user query and the list of loaded document metadata.
    Return a string answer (with optional source info you can surface separately).
    """
    if not documents:
        return "No documents loaded. Upload a PDF first, then ask a question."
    doc_names = ", ".join(d["name"] for d in documents)
    return (
        f"[RAG stub] Searching across: {doc_names}\n\n"
        f"Your query was: \"{query}\"\n\n"
        "Replace `rag_response()` in this file with your retrieval + generation logic."
    )


# ── Sidebar ───────────────────────────────────────────────────────────────────
with st.sidebar:
    st.markdown('<div class="sidebar-title">Documents</div>', unsafe_allow_html=True)

    # Upload
    uploaded = st.file_uploader(
        "Add a PDF",
        type=["pdf"],
        accept_multiple_files=False,
        label_visibility="collapsed",
    )

    if uploaded is not None:
        existing_names = [d["name"] for d in st.session_state.documents]
        if uploaded.name not in existing_names:
            save_pdf(uploaded)
            st.session_state.documents.insert(0, {
                "name": uploaded.name,
                "size": uploaded.size,
                "added": datetime.now(),
            })
            st.success("Saved.")
        else:
            st.info("Already in library.")

    st.markdown("<hr>", unsafe_allow_html=True)

    # Document list
    if st.session_state.documents:
        st.markdown(
            f'<div class="status-ok">{len(st.session_state.documents)} document{"s" if len(st.session_state.documents) != 1 else ""} loaded</div>',
            unsafe_allow_html=True
        )
        for doc in st.session_state.documents:
            st.markdown(f"""
            <div class="doc-card">
                <div class="doc-name">{doc['name']}</div>
                <div class="doc-meta">{format_size(doc['size'])} &nbsp;·&nbsp; {doc['added'].strftime('%d %b %Y')}</div>
            </div>
            """, unsafe_allow_html=True)

        st.markdown("<br>", unsafe_allow_html=True)
        col1, col2 = st.columns(2)
        with col1:
            if st.button("Clear chat"):
                st.session_state.messages = []
                st.rerun()
        with col2:
            with st.container():
                st.markdown('<div class="btn-ghost">', unsafe_allow_html=True)
                if st.button("Remove all"):
                    shutil.rmtree(UPLOAD_DIR)
                    UPLOAD_DIR.mkdir(exist_ok=True)
                    st.session_state.documents = []
                    st.session_state.messages = []
                    st.rerun()
                st.markdown('</div>', unsafe_allow_html=True)
    else:
        st.markdown(
            '<div class="status-empty">No documents yet.<br>Upload a PDF to get started.</div>',
            unsafe_allow_html=True
        )

    st.markdown("<hr>", unsafe_allow_html=True)
    st.markdown(
        f'<div class="doc-meta" style="color:#CCC;">Storage: {UPLOAD_DIR.resolve()}</div>',
        unsafe_allow_html=True
    )


# ── Main ──────────────────────────────────────────────────────────────────────
st.markdown("""
<div class="main-header">
    <div class="main-title">Document Chat</div>
    <div class="main-subtitle">Ask questions about your uploaded documents.</div>
</div>
""", unsafe_allow_html=True)

# Chat history
if st.session_state.messages:
    chat_html = '<div class="message-wrap">'
    for msg in st.session_state.messages:
        if msg["role"] == "user":
            chat_html += f'<div class="message-user"><div class="bubble-user">{msg["content"]}</div></div>'
        else:
            source_tag = ""
            if msg.get("source"):
                source_tag = f'<div><span class="source-tag">{msg["source"]}</span></div>'
            chat_html += f'<div class="message-assistant"><div class="bubble-assistant">{msg["content"]}{source_tag}</div></div>'
    chat_html += '</div>'
    st.markdown(chat_html, unsafe_allow_html=True)
else:
    st.markdown(
        '<div class="status-empty" style="padding: 4rem 0;">Upload a PDF, then ask anything about its contents.</div>',
        unsafe_allow_html=True
    )

st.markdown("<br>", unsafe_allow_html=True)

# Input row
col_input, col_send = st.columns([5, 1])
with col_input:
    query = st.text_input(
        "query",
        placeholder="Ask a question about your documents...",
        label_visibility="collapsed",
        key="query_input",
    )
with col_send:
    send = st.button("Send", use_container_width=True)

if send and query.strip():
    st.session_state.messages.append({"role": "user", "content": query.strip()})

    with st.spinner(""):
        answer = rag_response(query.strip(), st.session_state.documents)

    st.session_state.messages.append({
        "role": "assistant",
        "content": answer,
        "source": st.session_state.documents[0]["name"] if st.session_state.documents else None,
    })
    st.rerun()