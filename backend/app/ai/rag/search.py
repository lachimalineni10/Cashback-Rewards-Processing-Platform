# Step 1

# Imports:

import faiss
import numpy as np
from sentence_transformers import SentenceTransformer

from app.ai.rag.embed import generate_embeddings


# Load the same embedding model used to build the index, so the query
# vector lives in the same vector space as the stored chunk vectors.
model = SentenceTransformer(
    "sentence-transformers/all-MiniLM-L6-v2"
)

# Search Function
def search_documents(query, top_k=3):
    # Build the searchable FAISS index and keep the matching chunk metadata.
    index, chunks = create_faiss_index()

    # Turn the user's question into a vector (wrapped in a list because the
    # model expects a batch of texts, not a single string).
    query_embedding = model.encode([query])

    # FAISS requires float32 vectors, so cast to match that format.
    query_embedding = np.array(query_embedding).astype("float32")

    # Ask FAISS for the top_k closest chunk vectors to the query vector.
    # 'distances' = how far each match is, 'indices' = their positions.
    distances, indices = index.search(query_embedding, top_k)
    results = []

    # Map each returned position back to its original chunk of text.
    for idx in indices[0]:
        results.append(chunks[idx])

    return results

# What Happens Here?

# Suppose:
# What rewards do Gold users get?
# becomes:
# [0.111, 0.444, 0.777, ...]

# FAISS compares it with:
# Chunk 1 Vector
# Chunk 2 Vector
# Chunk 3 Vector
# ...

# and returns the closest vectors.


# Step 2

# Create index:

def create_faiss_index():
    # Get all chunk texts and their precomputed embedding vectors.
    chunks, embeddings = generate_embeddings()

    # FAISS needs a float32 NumPy array as input.
    embeddings = np.array(embeddings).astype("float32")

    # Number of values per vector (e.g. 384 for all-MiniLM-L6-v2); the index
    # must be created with this exact dimension.
    dimension  = embeddings.shape[1]

    # IndexFlatL2 does an exact nearest-neighbour search using L2 distance.
    index = faiss.IndexFlatL2(dimension)

    # Load every chunk vector into the index so it becomes searchable.
    index.add(embeddings)

    return index, chunks

# What is Happening?

# Example:
# Embedding
# [0.12, 0.45, 0.78, ...]

# gets stored inside:
# FAISS Index

# Think of FAISS as:
# Google Search
# for vectors

# Step 3
# Test:

if __name__ == "__main__":
    # index, chunks = create_faiss_index()

    # print("Total Vectors:", index.ntotal)

    # print("Sample Chunk:")
    # print(chunks[0]["text"])
    
    # query = "What cashback do Gold customers receive?"
    # query = "How does the referral program work?"
    query = "When will I receive my cashback?"

    # Run the full search pipeline for a sample query and print the matches.
    results = search_documents(query)

    print(f"\nQuery: {query}\n")

    for i, result in enumerate(results, start=1):
        print(f"Result {i}")
        print(result["text"])
        print("-" * 50)
    

# Interview Questions

# What is FAISS?
# FAISS (Facebook AI Similarity Search) is a library developed by Meta for efficient similarity search and clustering of high-dimensional vectors.

# Why store embeddings in FAISS?
# FAISS enables fast nearest-neighbor search, allowing retrieval of semantically similar documents from large collections of embeddings.

# What does IndexFlatL2 do?
# IndexFlatL2 performs exact similarity search using Euclidean (L2) distance between vectors.

# What is a vector index?
# A vector index is a data structure optimized for storing embeddings and performing efficient similarity searches.
    
# How does FAISS retrieval work?
# User queries are converted into embeddings. FAISS compares the query vector against stored document vectors and returns the most similar results based on vector distance.

# What is semantic search?
# Semantic search retrieves information based on meaning rather than exact keyword matching.

# Why is semantic search better than keyword search?
# Example:
# Query:
# What benefits do Gold members receive?

# Document:
# Gold customers receive 10% cashback.
# Keyword search may fail.
# Semantic search understands the meaning and retrieves the correct document.

# python -m app.ai.rag.search