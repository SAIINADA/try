import streamlit as st
import os
from summarizer import extract_text, summarize_text

st.title("📄 PDF Summarizer (Cached & Free)")

uploaded_file = st.file_uploader("Upload PDF", type="pdf")

os.makedirs("summaries", exist_ok=True)

@st.cache_data
def process_pdf(pdf_bytes):
    text = extract_text(pdf_bytes)
    summary = summarize_text(text)
    return summary

if uploaded_file:
    pdf_bytes = uploaded_file.read()
    file_name = uploaded_file.name.replace(".pdf", "")

    summary_path = f"summaries/{file_name}_summary.txt"

    if os.path.exists(summary_path):
        with open(summary_path, "r", encoding="utf-8") as f:
            summary = f.read()
        st.info("Loaded saved summary (no re-processing)")
    else:
        with st.spinner("Processing PDF (only once)..."):
            summary = process_pdf(pdf_bytes)
        with open(summary_path, "w", encoding="utf-8") as f:
            f.write(summary)
        st.success("Summary generated and saved")

    st.subheader("Summary")
    st.write(summary)

    st.download_button(
        "Download Summary",
        summary,
        file_name=f"{file_name}_summary.txt"
    )
