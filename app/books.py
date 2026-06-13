# ============================================================
#  AI Library Management System
#  File   : app/books.py — Book management functions
# ============================================================

import sys, os
sys.path.insert(0, os.path.join(os.path.dirname(__file__), ".."))
from database.db import run_query


def add_book(title, author_id, category_id, isbn, publisher, year, copies):
    """Add a new book to the library."""
    try:
        book_id = run_query(
            """INSERT INTO books (title, author_id, category_id, isbn, publisher, year, total_copies, available)
               VALUES (?, ?, ?, ?, ?, ?, ?, ?)""",
            (title, author_id, category_id, isbn, publisher, year, copies, copies),
            fetch="none"
        )
        print(f"  ✔ Book '{title}' added with ID {book_id}.")
        return book_id
    except Exception as e:
        print(f"  [ERROR] Could not add book: {e}")
        return None


def search_books(keyword):
    """Search books by title, author name, or category."""
    results = run_query(
        """SELECT b.book_id, b.title, a.name AS author, c.name AS category,
                  b.year, b.available, b.total_copies
           FROM books b
           JOIN authors   a ON b.author_id   = a.author_id
           JOIN categories c ON b.category_id = c.category_id
           WHERE b.title LIKE ? OR a.name LIKE ? OR c.name LIKE ?""",
        (f"%{keyword}%", f"%{keyword}%", f"%{keyword}%")
    )
    return results


def get_all_books():
    """Return all books with author and category info."""
    return run_query(
        """SELECT b.book_id, b.title, a.name AS author, c.name AS category,
                  b.year, b.available, b.total_copies
           FROM books b
           JOIN authors   a ON b.author_id   = a.author_id
           JOIN categories c ON b.category_id = c.category_id
           ORDER BY b.title"""
    )


def get_available_books():
    """Return only books that have copies available."""
    return run_query(
        """SELECT b.book_id, b.title, a.name AS author, c.name AS category, b.available
           FROM books b
           JOIN authors   a ON b.author_id   = a.author_id
           JOIN categories c ON b.category_id = c.category_id
           WHERE b.available > 0
           ORDER BY b.title"""
    )


def update_book(book_id, title=None, publisher=None, year=None, copies=None):
    """Update book details."""
    book = run_query("SELECT * FROM books WHERE book_id = ?", (book_id,), fetch="one")
    if not book:
        print(f"  [ERROR] Book ID {book_id} not found.")
        return False

    new_title     = title     or book["title"]
    new_publisher = publisher or book["publisher"]
    new_year      = year      or book["year"]
    new_copies    = copies    or book["total_copies"]

    run_query(
        "UPDATE books SET title=?, publisher=?, year=?, total_copies=? WHERE book_id=?",
        (new_title, new_publisher, new_year, new_copies, book_id),
        fetch="none"
    )
    print(f"  ✔ Book ID {book_id} updated.")
    return True


def remove_book(book_id):
    """Remove a book only if it has no active borrows."""
    active = run_query(
        "SELECT COUNT(*) as cnt FROM borrow_records WHERE book_id=? AND status!='returned'",
        (book_id,), fetch="one"
    )
    if active["cnt"] > 0:
        print(f"  [ERROR] Cannot remove — book has {active['cnt']} active borrow(s).")
        return False
    run_query("DELETE FROM books WHERE book_id=?", (book_id,), fetch="none")
    print(f"  ✔ Book ID {book_id} removed.")
    return True


def display_books(books):
    """Pretty-print a list of books."""
    if not books:
        print("  No books found.")
        return
    print(f"\n  {'ID':<5} {'Title':<35} {'Author':<22} {'Category':<14} {'Year':<6} {'Avail':<6} {'Total'}")
    print("  " + "-" * 95)
    for b in books:
        print(f"  {b['book_id']:<5} {b['title'][:33]:<35} {b['author'][:20]:<22} {b['category'][:12]:<14} {b['year']:<6} {b['available']:<6} {b['total_copies']}")
    print()
