import streamlit as st
from utils.pdf_reader import extract_text_from_pdf
from utils.summarizer import generate_summary

st.set_page_config(
    page_title="Smart Notes Generator",
    page_icon="📚"
)

st.title("📚 Smart Notes Generator")

uploaded_file = st.file_uploader(
    "Upload a PDF File",
    type=["pdf"]
)

if uploaded_file is not None:

    extracted_text = extract_text_from_pdf(uploaded_file)

    st.success("PDF uploaded successfully!")

    st.subheader("Extracted Text")

    st.text_area(
        "Content",
        extracted_text,
        height=300
    )
    if st.button("Generate Summary"):

        with st.spinner("Generating summary..."):

            summary = generate_summary(extracted_text)

        st.subheader("AI Generated Summary")

        st.write(summary)