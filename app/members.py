# ============================================================
#  AI Library Management System
#  File   : app/members.py — Member & borrowing functions
# ============================================================

import sys, os
sys.path.insert(0, os.path.join(os.path.dirname(__file__), ".."))
from database.db import run_query
from datetime import date, timedelta


# ── MEMBER FUNCTIONS ────────────────────────────────────────

def register_member(name, email, phone):
    """Register a new library member."""
    existing = run_query("SELECT member_id FROM members WHERE email=?", (email,), fetch="one")
    if existing:
        print(f"  [ERROR] Email '{email}' already registered.")
        return None
    try:
        member_id = run_query(
            "INSERT INTO members (name, email, phone, join_date) VALUES (?, ?, ?, ?)",
            (name, email, phone, str(date.today())),
            fetch="none"
        )
        print(f"  ✔ Member '{name}' registered with ID {member_id}.")
        return member_id
    except Exception as e:
        print(f"  [ERROR] Could not register member: {e}")
        return None


def get_all_members():
    """Return all active members."""
    return run_query(
        "SELECT member_id, name, email, phone, join_date, is_active FROM members ORDER BY name"
    )


def get_member_history(member_id):
    """Show full borrowing history for a member."""
    return run_query(
        """SELECT br.record_id, b.title, br.issue_date, br.due_date,
                  br.return_date, br.status
           FROM borrow_records br
           JOIN books b ON br.book_id = b.book_id
           WHERE br.member_id = ?
           ORDER BY br.issue_date DESC""",
        (member_id,)
    )


# ── BORROWING FUNCTIONS ─────────────────────────────────────

def issue_book(book_id, member_id, days=14):
    """
    Issue a book to a member.
    Rules:
    - Book must be available
    - Member must be active
    - Member cannot have more than 3 active borrows
    - Member cannot have more than 2 overdue books
    """
    # Check book availability
    book = run_query("SELECT * FROM books WHERE book_id=?", (book_id,), fetch="one")
    if not book:
        print(f"  [ERROR] Book ID {book_id} not found.")
        return False
    if book["available"] <= 0:
        print(f"  [ERROR] '{book['title']}' is not available.")
        return False

    # Check member status
    member = run_query("SELECT * FROM members WHERE member_id=?", (member_id,), fetch="one")
    if not member:
        print(f"  [ERROR] Member ID {member_id} not found.")
        return False
    if not member["is_active"]:
        print(f"  [ERROR] Member account is inactive.")
        return False

    # Check active borrows (max 3)
    active = run_query(
        "SELECT COUNT(*) as cnt FROM borrow_records WHERE member_id=? AND status!='returned'",
        (member_id,), fetch="one"
    )
    if active["cnt"] >= 3:
        print(f"  [ERROR] Member already has {active['cnt']} active borrows (max 3).")
        return False

    # Check overdue books (max 2)
    overdue = run_query(
        "SELECT COUNT(*) as cnt FROM borrow_records WHERE member_id=? AND status='overdue'",
        (member_id,), fetch="one"
    )
    if overdue["cnt"] >= 2:
        print(f"  [ERROR] Member has {overdue['cnt']} overdue books. Please return them first.")
        return False

    # Issue the book
    issue_date = date.today()
    due_date   = issue_date + timedelta(days=days)

    run_query(
        "INSERT INTO borrow_records (book_id, member_id, issue_date, due_date, status) VALUES (?,?,?,?,'borrowed')",
        (book_id, member_id, str(issue_date), str(due_date)),
        fetch="none"
    )
    run_query("UPDATE books SET available = available - 1 WHERE book_id=?", (book_id,), fetch="none")
    print(f"  ✔ '{book['title']}' issued to '{member['name']}'. Due: {due_date}")
    return True


def return_book(record_id):
    """Process a book return."""
    record = run_query("SELECT * FROM borrow_records WHERE record_id=?", (record_id,), fetch="one")
    if not record:
        print(f"  [ERROR] Record ID {record_id} not found.")
        return False
    if record["status"] == "returned":
        print(f"  [ERROR] This book was already returned.")
        return False

    return_date = date.today()
    run_query(
        "UPDATE borrow_records SET return_date=?, status='returned' WHERE record_id=?",
        (str(return_date), record_id), fetch="none"
    )
    run_query(
        "UPDATE books SET available = available + 1 WHERE book_id=?",
        (record["book_id"],), fetch="none"
    )

    # Calculate fine if overdue
    due = date.fromisoformat(record["due_date"])
    fine = max(0, (return_date - due).days) * 2
    if fine > 0:
        print(f"  ✔ Book returned. ⚠️  Overdue fine: Rs {fine}")
    else:
        print(f"  ✔ Book returned successfully. No fine.")
    return True


def get_overdue_books():
    """Return all currently overdue borrow records."""
    today = str(date.today())
    # Update statuses first
    run_query(
        "UPDATE borrow_records SET status='overdue' WHERE due_date < ? AND status='borrowed'",
        (today,), fetch="none"
    )
    return run_query(
        """SELECT br.record_id, b.title, m.name AS member, m.phone,
                  br.issue_date, br.due_date,
                  (julianday(?) - julianday(br.due_date)) AS days_overdue
           FROM borrow_records br
           JOIN books   b ON br.book_id   = b.book_id
           JOIN members m ON br.member_id = m.member_id
           WHERE br.status = 'overdue'
           ORDER BY days_overdue DESC""",
        (today,)
    )


def get_borrowed_books():
    """Return all currently borrowed books."""
    return run_query(
        """SELECT br.record_id, b.title, m.name AS member,
                  br.issue_date, br.due_date, br.status
           FROM borrow_records br
           JOIN books   b ON br.book_id   = b.book_id
           JOIN members m ON br.member_id = m.member_id
           WHERE br.status IN ('borrowed','overdue')
           ORDER BY br.due_date"""
    )


def display_members(members):
    """Pretty-print members list."""
    if not members:
        print("  No members found.")
        return
    print(f"\n  {'ID':<5} {'Name':<25} {'Email':<28} {'Phone':<14} {'Joined':<12} {'Active'}")
    print("  " + "-" * 90)
    for m in members:
        active = "Yes" if m["is_active"] else "No"
        print(f"  {m['member_id']:<5} {m['name'][:23]:<25} {m['email'][:26]:<28} {m['phone']:<14} {m['join_date']:<12} {active}")
    print()


def display_borrow_records(records):
    """Pretty-print borrow records."""
    if not records:
        print("  No records found.")
        return
    print(f"\n  {'ID':<5} {'Title':<30} {'Member':<20} {'Issued':<12} {'Due':<12} {'Status'}")
    print("  " + "-" * 90)
    for r in records:
        print(f"  {r['record_id']:<5} {r['title'][:28]:<30} {r['member'][:18]:<20} {r['issue_date']:<12} {r['due_date']:<12} {r['status']}")
    print()
