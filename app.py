import hashlib
import streamlit as st
import fitz

from config import MODEL
from retrieval import extract_pages_from_bytes, make_chunks, LocalRetriever
from llm import answer_question, check_ollama

st.set_page_config(page_title="CampusAI", page_icon="📘", layout="wide")
st.title("📘 CampusAI")
st.caption("A private, on-device assistant for university documents")
st.info("The PDF and questions are processed on this computer. Model responses use your local Ollama service.")

with st.sidebar:
    st.subheader("Local model")
    health = check_ollama()
    if health["ok"]:
        st.success("Ollama is reachable")
        st.caption("Configured model: " + MODEL)
        if MODEL not in health["models"]:
            st.warning("Model not found locally. Run: ollama pull " + MODEL)
    else:
        st.error("Ollama is not reachable")
        st.caption("Start Ollama, then try again.")
    st.divider()
    st.caption("Privacy: this app does not call a hosted LLM API. Do not upload confidential files unless you have permission.")

uploaded = st.file_uploader("Upload a public, text-based PDF (at least 40 pages)", type=["pdf"])
if uploaded:
    pdf_bytes = uploaded.getvalue()
    digest = hashlib.sha256(pdf_bytes).hexdigest()
    try:
        with st.spinner("Reading and indexing the document locally..."):
            pages = extract_pages_from_bytes(pdf_bytes)
            if not pages:
                st.error("No selectable text was found. Scanned PDFs need OCR, which is not included yet.")
                st.stop()
            doc = fitz.open(stream=pdf_bytes, filetype="pdf")
            total_pages = doc.page_count
            doc.close()
            chunks = make_chunks(pages)
            retriever = LocalRetriever(chunks)
        c1, c2, c3 = st.columns(3)
        c1.metric("PDF pages", total_pages)
        c2.metric("Pages with selectable text", len(pages))
        c3.metric("Indexed passages", len(chunks))
        if total_pages < 40:
            st.warning("The assignment requires a public document of at least 40 pages. This file has fewer than 40 pages.")
        st.success("Document indexed. Ask a question below.")
        question = st.text_input("Your question", placeholder="For example: What are the programme's core learning outcomes?")
        if st.button("Find answer", type="primary", disabled=not question.strip()):
            if not health["ok"] or MODEL not in health["models"]:
                st.error("The configured local model is unavailable. Check Ollama and the model name.")
            else:
                with st.spinner("Searching the document and generating a local answer..."):
                    passages = retriever.search(question)
                    result = answer_question(question, passages)
                st.subheader("Answer")
                st.write(result)
                st.subheader("Source passages")
                if passages:
                    for p in passages:
                        with st.expander("Page " + str(p["page"]) + " · relevance " + format(p["score"], ".3f")):
                            st.write(p["text"])
                else:
                    st.warning("No relevant passage was found. The assistant should not guess.")
    except Exception as exc:
        st.error("Could not process this PDF: " + str(exc))
        st.caption("Check that the PDF is readable and Ollama is running with the configured model.")
else:
    st.markdown("### How to use")
    st.write("1. Start Ollama and download the configured model. 2. Upload a public PDF. 3. Ask a question. 4. Open the source passages to verify the answer.")
    st.write("The assignment asks for a document with at least 40 pages. The app checks this and displays a warning if the file is shorter.")
