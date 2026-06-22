import streamlit as st

from pypdf import PdfReader

from sentence_transformers import (
    SentenceTransformer
)

from langchain_text_splitters import RecursiveCharacterTextSplitter

text_splitter = RecursiveCharacterTextSplitter(
    chunk_size=1000,
    chunk_overlap=200
)

import faiss
import numpy as np

from answer import generate_answer


st.set_page_config(
    page_title="AI Research Paper Assistant",
    layout="wide"
)

st.title(
    "📚 AI Research Paper Assistant"
)

embedding_model = SentenceTransformer(
    "all-MiniLM-L6-v2"
)


def extract_text(pdf_file):

    reader = PdfReader(pdf_file)

    text = ""

    for page in reader.pages:

        page_text = page.extract_text()

        if page_text:
            text += page_text

    return text


def create_chunks(text):

    splitter = (
        RecursiveCharacterTextSplitter(
            chunk_size=1000,
            chunk_overlap=200
        )
    )

    chunks = splitter.split_text(text)

    return chunks


def build_vector_store(chunks):

    embeddings = embedding_model.encode(
        chunks
    )

    dimension = embeddings.shape[1]

    index = faiss.IndexFlatL2(
        dimension
    )

    index.add(
        np.array(embeddings)
    )

    return index


def retrieve_context(
        question,
        index,
        chunks):

    question_embedding = (
        embedding_model.encode(
            [question]
        )
    )

    distances, indices = index.search(
        np.array(question_embedding),
        3
    )

    context = ""

    for idx in indices[0]:
        context += (
            chunks[idx] + "\n\n"
        )

    return context


uploaded_file = st.file_uploader(
    "Upload Research Paper PDF",
    type="pdf"
)

if uploaded_file:

    with st.spinner(
            "Processing PDF..."):

        text = extract_text(
            uploaded_file
        )

        chunks = create_chunks(
            text
        )

        index = build_vector_store(
            chunks
        )

    st.success(
        "PDF Processed Successfully"
    )

    question = st.text_input(
        "Ask a question"
    )

    if st.button(
            "Generate Answer"):

        with st.spinner(
                "Generating Answer..."):

            context = retrieve_context(
                question,
                index,
                chunks
            )

            answer = generate_answer(
                question,
                context
            )

        st.subheader(
            "Answer"
        )

        st.write(answer)