from pathlib import Path


# Folder that holds the knowledge base text files used for chunking.
KNOWLEDGE_BASE_DIR = Path("app/ai/knowledge_base")


def load_documents():
    documents = []

    # Read every .txt file in the knowledge base and keep its name as the source.
    for file_path in KNOWLEDGE_BASE_DIR.glob("*.txt"):
        with open(file_path, "r", encoding="utf-8") as file:
            content = file.read()

            documents.append(
                {
                    "source": file_path.name,
                    "content": content,
                }
            )

    return documents


def chunk_text(text, chunk_size=200):
    chunks = []

    # Split the text into fixed-size slices so each chunk stays within the limit.
    for i in range(0, len(text), chunk_size):
        chunks.append(text[i:i + chunk_size])

    return chunks


def create_chunks():
    documents = load_documents()

    all_chunks = []

    # Attach metadata to each chunk so later stages know where it came from.
    for document in documents:
        chunks = chunk_text(document["content"])

        for index, chunk in enumerate(chunks):
            all_chunks.append(
                {
                    "source": document["source"],
                    "chunk_id": index,
                    "text": chunk,
                }
            )

    return all_chunks


if __name__ == "__main__":
    chunks = create_chunks()

    # Simple CLI output for verifying how many chunks were produced.
    print(f"Total Chunks: {len(chunks)}")

    for chunk in chunks:
        print(chunk)
        
        
# Interview Questions

# What is chunking?
# Chunking is the process of splitting large documents into smaller sections before generating embeddings. It improves retrieval accuracy and reduces the amount of context sent to the LLM.

# Why not embed an entire document?
# Large documents contain multiple topics, making retrieval less precise. Chunking allows retrieval systems to return only the most relevant information.

# How do you choose chunk size?
# Chunk size is chosen based on retrieval quality and context requirements. Very small chunks lose context, while very large chunks reduce retrieval precision.

# What challenges did you face while building a RAG system?
# Initially I used fixed character-based chunking, which split sentences and words. This reduced retrieval quality. I later improved chunking strategies to preserve semantic meaning.