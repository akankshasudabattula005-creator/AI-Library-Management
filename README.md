# AI Library Management System

**Author: Akanksha Sudabattula**

---

## Overview

A full-stack AI-powered Library Management System built with Python and SQLite. Manages books, members, and borrowing records — with an intelligent RAG (Retrieval-Augmented Generation) assistant that answers questions from library documents.

---

## Features

| Phase | Feature |
|-------|---------|
| 1 | GitHub setup, planning, folder structure |
| 2 | SQL database — 6 tables with relationships |
| 3 | Python CRUD — books, members, borrowing |
| 4 | Analytics dashboard with 2 charts |
| 5 | RAG AI assistant — answers from library docs |
| 6 | Automated tests + documentation |

---

## Project Structure

```
AI-Library-Management/
├── main.py                    ← Entry point
├── requirements.txt
├── database/
│   ├── db.py                  ← DB connection
│   ├── schema.sql             ← Tables + sample data
│   └── library.db             ← Auto-created on first run
├── app/
│   ├── books.py               ← Book CRUD
│   └── members.py             ← Members + borrowing
├── dashboard/
│   └── analytics.py           ← Stats + charts
├── rag/
│   └── assistant.py           ← RAG AI assistant
├── tests/
│   └── test_library.py        ← Automated tests
└── docs/
    └── screenshots/
```

---

## Setup Instructions

### 1. Clone the repository
```bash
git clone https://github.com/YOUR_USERNAME/AI-Library-Management.git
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
The database is created automatically on first run.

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

## RAG Assistant

The AI assistant answers questions using only approved library documents:
- Library rules (borrowing limits, fines, membership)
- FAQs (registration, renewal, lost books)
- Book summaries (1984, Sapiens, etc.)

**Safety rules:**
- Answers only from library documents
- Clearly states when information is not found
- Shows source document for every answer

### Sample Questions Tested
1. How many books can I borrow?
2. What is the borrowing period?
3. What is the fine for overdue books?
4. What are the library hours?
5. How do I register as a member?
6. Can I renew my books?
7. What happens if I lose a book?
8. What is the book 1984 about?
9. What is Sapiens about?
10. How do I book a group study room?

---

## Limitations & Future Improvements

**Limitation:** The RAG assistant uses keyword-based retrieval. For complex questions, a semantic embedding model (like sentence-transformers) would improve accuracy.

**Future Improvement:** Add a web-based UI using Flask or Streamlit for better usability. Also add email notifications for overdue books.

---

*Built as part of AI/ML Project Assignment*
