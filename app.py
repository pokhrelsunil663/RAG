import streamlit as st
from datetime import datetime

# -------------------- PAGE SETTINGS --------------------
st.set_page_config(
    page_title="PDFHelp AI | Sunil Pokhrel",
    page_icon="📚",
    layout="wide",
    initial_sidebar_state="expanded",
)

# -------------------- SESSION DATA --------------------
if "documents" not in st.session_state:
    st.session_state.documents = {}
if "messages" not in st.session_state:
    st.session_state.messages = []
if "question_count" not in st.session_state:
    st.session_state.question_count = 0
if "active_page" not in st.session_state:
    st.session_state.active_page = "Dashboard"

# -------------------- PROFESSIONAL DARK THEME --------------------
st.markdown("""
<style>
:root {
    --bg: #0b1120;
    --panel: #121c30;
    --panel2: #18243b;
    --border: #2a3855;
    --text: #edf2ff;
    --muted: #9aa9c4;
    --accent: #9273f6;
}
.stApp { background: var(--bg); color: var(--text); }
header[data-testid="stHeader"] { background: rgba(11,17,32,.8); }
.block-container { max-width: 1280px; padding-top: 1.8rem; padding-bottom: 2.5rem; }
section[data-testid="stSidebar"] {
    background: #0e1729;
    border-right: 1px solid var(--border);
}
section[data-testid="stSidebar"] .block-container { padding-top: 1.5rem; }
.brand { display:flex; align-items:center; gap:12px; padding: 4px 0 18px; }
.avatar {
    width:46px; height:46px; border-radius:50%;
    display:flex; align-items:center; justify-content:center;
    background:linear-gradient(135deg,#8b5cf6,#4263d8);
    color:white; font-weight:800; font-size:16px;
    border:2px solid #a99afc;
}
.brand-name { color:#f8fafc; font-size:18px; font-weight:750; line-height:1.2; }
.brand-sub { color:#9aa9c4; font-size:12px; margin-top:3px; }
.hero {
    padding: 30px 32px; border-radius: 20px; margin-bottom: 22px;
    background: radial-gradient(circle at 85% 15%,rgba(124,92,246,.28),transparent 34%),
                linear-gradient(120deg,#172747,#1b2140 65%,#20234a);
    border: 1px solid #35466c;
}
.hero-kicker { color:#b8a7ff; font-size:12px; font-weight:700; letter-spacing:1.5px; text-transform:uppercase; }
.hero h1 { color:#fff; font-size:34px; margin:9px 0 8px; }
.hero p { color:#c2cde0; font-size:15px; margin:0; max-width:720px; }
.section-heading { color:#f1f5ff; font-size:19px; font-weight:700; margin:26px 0 12px; }
.panel {
    background:var(--panel); border:1px solid var(--border);
    border-radius:16px; padding:18px; min-height:125px;
}
.panel-icon { font-size:22px; }
.panel-title { color:#e8eaff; font-weight:700; margin:8px 0 5px; }
.panel-copy { color:var(--muted); font-size:13px; line-height:1.5; }
.stButton > button {
    border-radius:10px; border:1px solid #6e5bd0;
    background:linear-gradient(100deg,#7549dc,#4f5fd2);
    color:white; font-weight:650; min-height:42px;
}
.stButton > button:hover { color:white; border-color:#b9aaff; }
[data-testid="stMetric"] {
    background:var(--panel); border:1px solid var(--border);
    border-radius:14px; padding:13px 15px;
}
[data-testid="stFileUploader"] {
    background:#131f34; border:1px dashed #66759a;
    border-radius:15px; padding:12px;
}
[data-testid="stChatInput"] { border:1px solid #3b4c70; }
div[data-testid="stChatMessage"] { background:#121c30; border:1px solid #263653; border-radius:14px; }
.muted { color:var(--muted); font-size:13px; }
.footer { color:#71809c; text-align:center; padding:30px 0 8px; font-size:12px; }
hr { border-color:#263653; }
</style>
""", unsafe_allow_html=True)

# -------------------- SIDEBAR --------------------
with st.sidebar:
    st.markdown("""
    <div class="brand">
      <div class="avatar">SP</div>
      <div>
        <div class="brand-name">PDFHelp AI</div>
        <div class="brand-sub">by Sunil Pokhrel</div>
      </div>
    </div>
    """, unsafe_allow_html=True)
    st.divider()

    pages = ["Dashboard", "AI Chat", "My Documents", "About"]
    selected = st.radio(
        "MENU", pages,
        index=pages.index(st.session_state.active_page),
        label_visibility="visible",
    )
    st.session_state.active_page = selected

    st.divider()
    st.markdown("**YOUR DOCUMENTS**")
    if st.session_state.documents:
        for filename in st.session_state.documents:
            st.caption(f"📄 {filename}")
    else:
        st.caption("Your uploaded PDFs will appear here.")

    st.divider()
    st.markdown("🟢 **Workspace ready**")
    st.caption("Document AI features are added in the next build steps.")
    st.caption("PDFHelp AI · Version 1.0")

# -------------------- DASHBOARD --------------------
if selected == "Dashboard":
    st.markdown("""
    <div class="hero">
      <div class="hero-kicker">Your personal learning workspace</div>
      <h1>Welcome back, Sunil 👋</h1>
      <p>Upload your study materials, ask questions, and make learning easier.
      Your documents will become a searchable knowledge base.</p>
    </div>
    """, unsafe_allow_html=True)

    m1, m2, m3 = st.columns(3)
    m1.metric("PDF documents", len(st.session_state.documents))
    m2.metric("Questions asked", st.session_state.question_count)
    m3.metric("Assistant", "PDFHelp AI")

    st.markdown('<div class="section-heading">Get started</div>', unsafe_allow_html=True)
    c1, c2, c3 = st.columns(3)
    with c1:
        st.markdown('<div class="panel"><div class="panel-icon">📄</div><div class="panel-title">Add your PDFs</div><div class="panel-copy">Upload lecture notes, assignments, textbooks and other PDF materials.</div></div>', unsafe_allow_html=True)
    with c2:
        st.markdown('<div class="panel"><div class="panel-icon">💬</div><div class="panel-title">Ask your documents</div><div class="panel-copy">Ask questions in everyday language and find relevant information.</div></div>', unsafe_allow_html=True)
    with c3:
        st.markdown('<div class="panel"><div class="panel-icon">✨</div><div class="panel-title">Understand faster</div><div class="panel-copy">Get clear explanations grounded in your uploaded study materials.</div></div>', unsafe_allow_html=True)

    st.markdown('<div class="section-heading">Upload study materials</div>', unsafe_allow_html=True)
    uploads = st.file_uploader(
        "Choose PDF files",
        type=["pdf"],
        accept_multiple_files=True,
        help="You can select more than one PDF. Text extraction will be enabled in Step 2.",
    )
    if uploads:
        for item in uploads:
            st.session_state.documents[item.name] = item.getvalue()
        st.success(f"{len(uploads)} PDF file(s) selected in this session.")
        st.caption("Step 1 stores the selected file data in the current session. PDF text extraction and AI search are not active yet.")

    st.markdown('<div class="footer">PDFHelp AI · Developed by Sunil Pokhrel</div>', unsafe_allow_html=True)

# -------------------- CHAT --------------------
elif selected == "AI Chat":
    st.title("AI Chat")
    st.caption("Chat with your study materials. The RAG engine will be connected in upcoming steps.")
    if not st.session_state.documents:
        st.info("Start by uploading PDF files from the Dashboard.")
    for item in st.session_state.messages:
        with st.chat_message(item["role"]):
            st.markdown(item["content"])
    prompt = st.chat_input("Ask a question about your PDFs...")
    if prompt:
        st.session_state.messages.append({"role":"user","content":prompt})
        st.session_state.question_count += 1
        with st.chat_message("user"):
            st.markdown(prompt)
        response = ("Thanks for your question. The Gemini + PDF retrieval engine is not connected in Step 1. "
                    "In the next steps, this chat will answer using the content of your uploaded PDFs.")
        st.session_state.messages.append({"role":"assistant","content":response})
        with st.chat_message("assistant"):
            st.markdown(response)

# -------------------- DOCUMENT LIBRARY --------------------
elif selected == "My Documents":
    st.title("My Documents")
    st.caption("Files selected in your current app session.")
    if st.session_state.documents:
        for name in list(st.session_state.documents):
            left, right = st.columns([6,1])
            left.markdown(f"📄 **{name}**")
            if right.button("Remove", key=f"remove_{name}"):
                del st.session_state.documents[name]
                st.rerun()
        if st.button("Remove all documents"):
            st.session_state.documents.clear()
            st.rerun()
    else:
        st.info("No documents yet. Upload PDFs from the Dashboard.")

# -------------------- ABOUT --------------------
elif selected == "About":
    st.title("About PDFHelp AI")
    st.markdown("""
    **PDFHelp AI** is a personal AI study assistant project by **Sunil Pokhrel**.

    The planned application uses Retrieval-Augmented Generation (RAG) to retrieve
    useful passages from PDF documents and use them as context for AI answers.

    **Planned technology**
    - Python and Streamlit
    - PyPDF for PDF text extraction
    - LangChain for the RAG workflow
    - Google Gemini for answer generation
    - Embeddings and FAISS for semantic search
    """)
    st.info("This first version is the interface foundation. PDF extraction, vector search and Gemini answers are added step by step.")
