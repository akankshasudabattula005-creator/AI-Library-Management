# ============================================================
#  AI Library Management System
#  File   : rag/assistant.py — RAG Library Assistant
# ============================================================

import sys, os
sys.path.insert(0, os.path.join(os.path.dirname(__file__), ".."))
from database.db import run_query
import re


def load_documents():
    """Load all library documents from the database."""
    docs = run_query("SELECT doc_id, title, content, doc_type FROM library_documents")
    return [{"id": d["doc_id"], "title": d["title"],
             "content": d["content"], "type": d["doc_type"]} for d in docs]


def chunk_text(text, chunk_size=150):
    """Split text into overlapping chunks of ~chunk_size words."""
    words  = text.split()
    chunks = []
    step   = chunk_size - 20  # 20-word overlap
    for i in range(0, len(words), step):
        chunk = " ".join(words[i:i + chunk_size])
        if chunk:
            chunks.append(chunk)
    return chunks


def keyword_score(query: str, text: str) -> float:
    """
    Simple TF-based relevance score.
    Counts how many query keywords appear in the text.
    """
    query_words = set(re.sub(r"[^a-z0-9 ]", "", query.lower()).split())
    text_lower  = text.lower()

    # Remove common stop words
    stop_words = {"what", "how", "when", "where", "is", "are", "the",
                  "a", "an", "do", "i", "can", "my", "to", "of", "in",
                  "and", "or", "for", "does", "will", "be", "have"}
    query_words -= stop_words

    if not query_words:
        return 0.0

    matches = sum(1 for w in query_words if w in text_lower)
    score   = matches / len(query_words)

    # Boost score if query phrase appears directly
    if query.lower() in text_lower:
        score += 0.5

    return score


def retrieve_relevant_chunks(query: str, top_k: int = 3):
    """Find the most relevant document chunks for a query."""
    documents = load_documents()
    scored    = []

    for doc in documents:
        chunks = chunk_text(doc["content"])
        for chunk in chunks:
            score = keyword_score(query, chunk)
            if score > 0:
                scored.append({
                    "score"  : score,
                    "chunk"  : chunk,
                    "source" : doc["title"],
                    "type"   : doc["type"]
                })

    # Sort by score descending
    scored.sort(key=lambda x: x["score"], reverse=True)
    return scored[:top_k]


def generate_answer(query: str) -> dict:
    """
    RAG pipeline:
    1. Retrieve relevant chunks
    2. Build context
    3. Extract answer from context
    Returns answer + source used
    """
    chunks = retrieve_relevant_chunks(query, top_k=3)

    if not chunks or chunks[0]["score"] < 0.35:
        return {
            "answer" : "I'm sorry, I don't have information about that in the library documents. Please ask the librarian at the front desk.",
            "source" : "N/A",
            "found"  : False
        }

    # Build context from top chunks
    context = " ".join([c["chunk"] for c in chunks[:2]])
    source  = chunks[0]["source"]

    # Extract most relevant sentence from context
    sentences = re.split(r"(?<=[.?!])\s+", context)
    query_words = set(re.sub(r"[^a-z0-9 ]", "", query.lower()).split())
    stop_words  = {"what","how","when","where","is","are","the","a","an",
                   "do","i","can","my","to","of","in","and","or","for"}
    query_words -= stop_words

    best_sentence = ""
    best_score    = 0

    for sent in sentences:
        score = sum(1 for w in query_words if w in sent.lower())
        if score > best_score:
            best_score    = score
            best_sentence = sent

    # Return the most relevant part of context
    answer = best_sentence if best_sentence else context[:400]

    return {
        "answer" : answer.strip(),
        "source" : source,
        "found"  : True
    }


def run_assistant():
    """Interactive RAG assistant loop."""
    print(f"\n{'='*60}")
    print("  🤖 AI LIBRARY ASSISTANT")
    print("  Ask me anything about library rules, borrowing, or books!")
    print("  Type 'exit' to go back to main menu.")
    print(f"{'='*60}\n")

    # Pre-loaded test questions
    test_questions = [
        "How many books can I borrow?",
        "What is the borrowing period?",
        "What is the fine for overdue books?",
        "What are the library hours?",
        "How do I register as a member?",
        "Can I renew my books?",
        "What happens if I lose a book?",
        "What is the book 1984 about?",
        "What is Sapiens about?",
        "How do I book a group study room?",
    ]

    while True:
        print("  💡 Sample questions you can ask:")
        for i, q in enumerate(test_questions[:5], 1):
            print(f"     {i}. {q}")
        print()

        user_input = input("  You: ").strip()

        if user_input.lower() in ("exit", "quit", "back"):
            break

        if not user_input:
            continue

        result = generate_answer(user_input)

        print(f"\n  🤖 Assistant: {result['answer']}")
        print(f"  📄 Source    : {result['source']}")
        if not result["found"]:
            print("  ℹ️  No matching document found — answer is not available.")
        print()
