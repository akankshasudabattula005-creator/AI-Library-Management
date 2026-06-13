# AI Library Management System

**Author: Akanksha Sudabattula**

---

## Overview

A full-stack AI-powered Library Management System built with Python and SQLite. Manages books, members, and borrowing records — with an intelligent RAG (Retrieval-Augmented Generation) assistant that answers questions from library documents.

---

## Architecture

```
User Input
    │
    ▼
main.py (Menu Router)
    ├── app/books.py        → Book CRUD operations
    ├── app/members.py      → Member registration + borrowing
    ├── dashboard/analytics.py → Stats + 3 charts
    ├── rag/assistant.py    → RAG AI question answering
    └── database/db.py      → SQLite connection manager
                                    │
                                    ▼
                            database/library.db
                            (6 tables, auto-created)
```

---

## Project Structure

```
AI-Library-Management/
├── main.py                      ← Entry point
├── requirements.txt
├── README.md
├── .gitignore
├── database/
│   ├── db.py                    ← DB connection
│   ├── schema.sql               ← Tables + sample data
│   ├── queries.sql              ← Useful SQL queries
│   └── library.db               ← Auto-created on first run
├── app/
│   ├── books.py                 ← Book CRUD
│   └── members.py               ← Members + borrowing
├── dashboard/
│   ├── analytics.py             ← Stats + 3 charts
│   └── library_charts.png       ← Auto-generated charts
├── rag/
│   └── assistant.py             ← RAG AI assistant
├── tests/
│   └── test_library.py          ← 10 automated tests
└── docs/
    └── rag_test_results.md      ← RAG test documentation
```

---

## Setup Instructions

### 1. Clone the repository
```bash
git clone https://github.com/akankshasudabattula005-creator/AI-Library-Management.git
cd AI-Library-Management
```

### 2. Install dependencies
```bash
pip install -r requirements.txt
```

### 3. Run the application
```bash
python main.py
```
Database is created automatically on first run with sample data.

### 4. Run tests
```bash
python tests/test_library.py
```

---

## Database Schema

| Table | Description |
|-------|-------------|
| `books` | Book records with availability tracking |
| `authors` | Author information |
| `categories` | Book categories |
| `members` | Library member accounts |
| `borrow_records` | Issue/return history with due dates |
| `library_documents` | RAG source documents (rules, FAQs, summaries) |

---

## Features

| # | Feature | Description |
|---|---------|-------------|
| 1 | Book Management | Add, search, update, remove books |
| 2 | Member Management | Register members, view history |
| 3 | Borrow & Return | Issue books, process returns, calculate fines |
| 4 | Analytics Dashboard | Stats + 3 charts + written findings |
| 5 | RAG AI Assistant | Answers from library documents with source |
| 6 | Automated Tests | 10 tests — 10/10 passing |

---

## RAG Assistant

Answers questions using only approved library documents:
- **Rules** — borrowing limits, fines, membership policies
- **FAQs** — registration, renewal, lost books
- **Summaries** — 1984, Sapiens book descriptions

**Safety rules:**
- Answers ONLY from library documents
- Says "I don't know" when not found
- Shows source document for every answer

See `docs/rag_test_results.md` for all 10 test results.

---

## Test Results

**10/10 tests passing — 0 failed**

| Test | Result |
|------|--------|
| test_database_initialized | ✅ |
| test_search_books | ✅ |
| test_search_books_no_result | ✅ |
| test_register_member | ✅ |
| test_register_duplicate_member | ✅ |
| test_issue_and_return_book | ✅ |
| test_rag_known_question | ✅ |
| test_rag_unknown_question | ✅ |
| test_rag_library_hours | ✅ |
| test_rag_fine_question | ✅ |

---

## Limitations & Future Improvements

**Limitation:** The RAG assistant uses keyword-based retrieval. For complex or ambiguous questions, a semantic embedding model would improve accuracy.

**Future Improvement:** Add a web-based UI using Flask or Streamlit. Add email notifications for overdue books automatically.

---

## GitHub

https://github.com/akankshasudabattula005-creator/AI-Library-Management
