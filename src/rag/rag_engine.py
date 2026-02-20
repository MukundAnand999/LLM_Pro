import os
from sentence_transformers import SentenceTransformer
import faiss
import numpy as np

# Load embedding model
embedding_model = SentenceTransformer("all-MiniLM-L6-v2")

# Global variables
index = None
documents = []

def load_knowledge_base(file_path="data/medical_guidelines.txt"):
    global index, documents

    if not os.path.exists(file_path):
        raise FileNotFoundError("Medical guidelines file not found.")

    with open(file_path, "r", encoding="utf-8") as f:
        text = f.read()

    # Split into chunks (simple split by double newline)
    documents = [chunk.strip() for chunk in text.split("\n\n") if chunk.strip()]

    embeddings = embedding_model.encode(documents)

    dimension = embeddings.shape[1]
    index = faiss.IndexFlatL2(dimension)
    index.add(np.array(embeddings))

def retrieve_relevant_context(query, top_k=2):
    global index, documents

    if index is None:
        load_knowledge_base()

    query_embedding = embedding_model.encode([query])
    distances, indices = index.search(np.array(query_embedding), top_k)

    results = [documents[i] for i in indices[0]]

    return "\n\n".join(results)