from langchain_text_splitters import RecursiveCharacterTextSplitter
from sentence_transformers import SentenceTransformer
import faiss
import numpy as np

def create_chunks(text):

    splitter = RecursiveCharacterTextSplitter(
        chunk_size=1000,
        chunk_overlap=200
    )

    chunks = splitter.split_text(text)

    return chunks

embedding_model = SentenceTransformer(
    "all-MiniLM-L6-v2"
)

def create_embeddings(chunks):

    embeddings = embedding_model.encode(
        chunks
    )

    return embeddings

def build_index(embeddings):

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
        chunks,
        top_k=3):

    question_embedding = (
        embedding_model.encode(
            [question]
        )
    )

    D, I = index.search(
        np.array(question_embedding),
        top_k
    )

    context = ""

    for idx in I[0]:
        context += chunks[idx]

    return context