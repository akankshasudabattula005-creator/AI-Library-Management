# ============================================================
#  AI Library Management System
#  Author : Akanksha Sudabattula
#  File   : main.py — Main menu and application entry point
# ============================================================

import sys, os
sys.path.insert(0, os.path.dirname(__file__))

from database.db       import initialize_database
from app.books         import (add_book, search_books, get_all_books,
                                get_available_books, update_book,
                                remove_book, display_books)
from app.members       import (register_member, get_all_members,
                                get_member_history, issue_book,
                                return_book, get_overdue_books,
                                get_borrowed_books, display_members,
                                display_borrow_records)
from dashboard.analytics import print_dashboard, generate_charts
from rag.assistant       import run_assistant


# ============================================================
# INPUT HELPERS
# ============================================================

def get_input(prompt, required=True):
    while True:
        val = input(prompt).strip()
        if val or not required:
            return val
        print("  This field cannot be empty.")


def get_int(prompt, min_val=1, max_val=99999):
    while True:
        try:
            val = int(input(prompt))
            if min_val <= val <= max_val:
                return val
            print(f"  Enter a number between {min_val} and {max_val}.")
        except ValueError:
            print("  Please enter a valid number.")


# ============================================================
# BOOK MENU
# ============================================================

def book_menu():
    while True:
        print("""
  ┌─────────────────────────────────┐
  │       📚 BOOK MANAGEMENT        │
  ├─────────────────────────────────┤
  │  1. View all books              │
  │  2. Search books                │
  │  3. View available books        │
  │  4. Add new book                │
  │  5. Update book                 │
  │  6. Remove book                 │
  │  0. Back to main menu           │
  └─────────────────────────────────┘""")
        choice = input("  Choice: ").strip()

        if choice == "1":
            display_books(get_all_books())

        elif choice == "2":
            kw = get_input("  Search keyword: ")
            display_books(search_books(kw))

        elif choice == "3":
            display_books(get_available_books())

        elif choice == "4":
            print("\n  --- Add New Book ---")
            title      = get_input("  Title          : ")
            author_id  = get_int  ("  Author ID      : ")
            cat_id     = get_int  ("  Category ID    : ")
            isbn       = get_input("  ISBN           : ", required=False)
            publisher  = get_input("  Publisher      : ", required=False)
            year       = get_int  ("  Year           : ", 1000, 2100)
            copies     = get_int  ("  Copies         : ", 1, 999)
            add_book(title, author_id, cat_id, isbn, publisher, year, copies)

        elif choice == "5":
            book_id = get_int("  Book ID to update: ")
            print("  Leave blank to keep current value.")
            title     = get_input("  New title     (or blank): ", required=False) or None
            publisher = get_input("  New publisher (or blank): ", required=False) or None
            update_book(book_id, title=title, publisher=publisher)

        elif choice == "6":
            book_id = get_int("  Book ID to remove: ")
            remove_book(book_id)

        elif choice == "0":
            break
        else:
            print("  Invalid choice.")


# ============================================================
# MEMBER MENU
# ============================================================

def member_menu():
    while True:
        print("""
  ┌─────────────────────────────────┐
  │      👥 MEMBER MANAGEMENT       │
  ├─────────────────────────────────┤
  │  1. View all members            │
  │  2. Register new member         │
  │  3. View member history         │
  │  0. Back to main menu           │
  └─────────────────────────────────┘""")
        choice = input("  Choice: ").strip()

        if choice == "1":
            display_members(get_all_members())

        elif choice == "2":
            print("\n  --- Register New Member ---")
            name  = get_input("  Full name : ")
            email = get_input("  Email     : ")
            phone = get_input("  Phone     : ")
            register_member(name, email, phone)

        elif choice == "3":
            member_id = get_int("  Member ID: ")
            records   = get_member_history(member_id)
            display_borrow_records(records)

        elif choice == "0":
            break
        else:
            print("  Invalid choice.")


# ============================================================
# BORROW MENU
# ============================================================

def borrow_menu():
    while True:
        print("""
  ┌─────────────────────────────────┐
  │      📖 BORROW MANAGEMENT       │
  ├─────────────────────────────────┤
  │  1. Issue a book                │
  │  2. Return a book               │
  │  3. View all borrowed books     │
  │  4. View overdue books          │
  │  0. Back to main menu           │
  └─────────────────────────────────┘""")
        choice = input("  Choice: ").strip()

        if choice == "1":
            book_id   = get_int("  Book ID  : ")
            member_id = get_int("  Member ID: ")
            issue_book(book_id, member_id)

        elif choice == "2":
            record_id = get_int("  Record ID: ")
            return_book(record_id)

        elif choice == "3":
            display_borrow_records(get_borrowed_books())

        elif choice == "4":
            overdue = get_overdue_books()
            if not overdue:
                print("  No overdue books.")
            else:
                print(f"\n  {'ID':<5} {'Title':<30} {'Member':<20} {'Due Date':<12} {'Days Overdue'}")
                print("  " + "-" * 80)
                for o in overdue:
                    print(f"  {o['record_id']:<5} {o['title'][:28]:<30} {o['member'][:18]:<20} {o['due_date']:<12} {int(o['days_overdue'])} days")
                print()

        elif choice == "0":
            break
        else:
            print("  Invalid choice.")


# ============================================================
# MAIN MENU
# ============================================================

def main_menu():
    print("""
╔══════════════════════════════════════════════╗
║     AI Library Management System            ║
║     CodeVedX  ·  Akanksha Sudabattula        ║
╠══════════════════════════════════════════════╣
║  1. 📚 Book Management                       ║
║  2. 👥 Member Management                     ║
║  3. 📖 Borrow / Return                       ║
║  4. 📊 Analytics Dashboard                   ║
║  5. 📈 Generate Charts                       ║
║  6. 🤖 AI Library Assistant (RAG)            ║
║  0. ❌ Exit                                  ║
╚══════════════════════════════════════════════╝""")


def main():
    print("\n  Welcome to the AI Library Management System!")
    initialize_database()

    while True:
        main_menu()
        choice = input("  Enter choice: ").strip()

        if   choice == "1": book_menu()
        elif choice == "2": member_menu()
        elif choice == "3": borrow_menu()
        elif choice == "4": print_dashboard()
        elif choice == "5": generate_charts()
        elif choice == "6": run_assistant()
        elif choice == "0":
            print("\n  Goodbye! 👋\n")
            break
        else:
            print("  Invalid choice. Please enter 0-6.")


if __name__ == "__main__":
    main()
