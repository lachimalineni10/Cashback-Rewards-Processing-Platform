from app.ai.rag.search import search_documents
from app.ai.llm.gemini_service import generate_response

def build_context(results):
    return "\n\n".join(result["text"] for result in results)

def answer_question(question: str):
    results = search_documents(question, top_k=3)
    context = build_context(results)
    prompt  = f"""
                You are a Cashback Rewards Assistant.

                Answer only using the provided context.

                If the answer is not available in the context,
                say "I could not find that information."

                Context:
                {context}

                Question:
                {question}
                """
    
    answer  = generate_response(prompt)
    sources = list(set(result["source"] for result in results))
    
    return {
        "answer"  : answer,
        "sources" : sources
    }
    
    

# Interview Knowledge

# What happens after retrieval?
# The retrieved chunks are combined into a prompt and provided to the LLM as context. The LLM generates a response grounded in the retrieved information instead of relying solely on its training data.

# Why does RAG reduce hallucinations?
# Because the model receives relevant business context during inference, allowing it to generate responses based on retrieved information rather than guessing from pre-trained knowledge.

# How do you reduce hallucinations in a RAG system?
# I retrieve relevant context from a knowledge base, constrain the LLM to answer only from retrieved content, and return source references so responses can be verified.