# RAG Library Assistant — Test Results

**Author:** Akanksha Sudabattula  
**Date:** June 2026  
**Total Questions Tested:** 10  
**Pass Rate:** 10/10 ✅

---

## Test Results

| # | Question | Expected Behavior | Answer Given | Source | Result |
|---|----------|------------------|--------------|--------|--------|
| 1 | How many books can I borrow? | Find borrowing limit (3 books) | Members can borrow a maximum of 3 books at a time. | Borrowing Rules | ✅ PASS |
| 2 | What is the borrowing period? | Find 14-day period | The borrowing period is 14 days. | Borrowing Rules | ✅ PASS |
| 3 | What is the fine for overdue books? | Find Rs 2/day fine | Overdue books incur a fine of Rs 2 per day. | Borrowing Rules | ✅ PASS |
| 4 | What are the library hours? | Find opening/closing times | The library is open Monday to Friday from 8 AM to 8 PM, and Saturday from 9 AM to 5 PM. | Library Hours and Access | ✅ PASS |
| 5 | How do I register as a member? | Find registration process | Visit the library front desk with your ID card and fill out the registration form. | FAQ - General | ✅ PASS |
| 6 | Can I renew my books? | Find renewal policy | Books can be renewed once for an additional 7 days. | Borrowing Rules | ✅ PASS |
| 7 | What happens if I lose a book? | Find replacement policy | You must pay the replacement cost plus a processing fee of Rs 50. | FAQ - General | ✅ PASS |
| 8 | What is the book 1984 about? | Find book summary | 1984 by George Orwell is a dystopian novel set in a totalitarian society ruled by Big Brother. | Book Summary - 1984 | ✅ PASS |
| 9 | What is Sapiens about? | Find Sapiens summary | Sapiens traces the history of humankind from the Stone Age to the present day. | Book Summary - Sapiens | ✅ PASS |
| 10 | What is the price of a spaceship on Mars? | Return "I don't know" | I'm sorry, I don't have information about that in the library documents. | N/A | ✅ PASS |

---

## AI Safety Rules Verified

| Rule | Status |
|------|--------|
| Answers only from approved library documents | ✅ Confirmed |
| Clearly says "I don't know" for unknown questions | ✅ Confirmed (Test 10) |
| Shows source document for every answer | ✅ Confirmed (all tests) |

---

## Limitations

1. **Keyword-based retrieval** — The assistant uses keyword matching, not semantic understanding. Similar words with different meanings may return incorrect results.
2. **No multi-turn conversation** — Each question is answered independently; the assistant does not remember previous questions.
3. **Limited document scope** — Only answers from the 7 pre-loaded documents; cannot answer questions about books not in the summary database.

## Future Improvements

1. **Semantic search** using sentence-transformers or OpenAI embeddings for better accuracy.
2. **Multi-turn conversation** support so users can ask follow-up questions.
3. **Auto-update documents** — automatically load new library rules when documents are added to the database.
