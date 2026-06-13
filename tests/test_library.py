# ============================================================
#  AI Library Management System
#  File   : tests/test_library.py — Automated tests
# ============================================================

import sys, os
sys.path.insert(0, os.path.join(os.path.dirname(__file__), ".."))

from database.db     import initialize_database, run_query
from app.books       import add_book, search_books, remove_book
from app.members     import register_member, issue_book, return_book
from rag.assistant   import generate_answer, retrieve_relevant_chunks


def test_database_initialized():
    initialize_database()
    books = run_query("SELECT COUNT(*) as n FROM books", fetch="one")
    assert books["n"] > 0, "Books table should have sample data"
    print("  ✔ test_database_initialized passed")


def test_search_books():
    results = search_books("1984")
    assert len(results) > 0, "Should find '1984'"
    print("  ✔ test_search_books passed")


def test_search_books_no_result():
    results = search_books("xyznonexistentbook123")
    assert len(results) == 0, "Should return empty for unknown book"
    print("  ✔ test_search_books_no_result passed")


def test_register_member():
    member_id = register_member("Test User", "testuser_unique@test.com", "9999999999")
    assert member_id is not None, "Should register new member"
    print("  ✔ test_register_member passed")


def test_register_duplicate_member():
    member_id = register_member("Test User 2", "testuser_unique@test.com", "9999999998")
    assert member_id is None, "Should reject duplicate email"
    print("  ✔ test_register_duplicate_member passed")


def test_issue_and_return_book():
    # Add test book
    book_id = add_book("Test Book XYZ", 1, 1, "999-TEST-XYZ", "Test Publisher", 2024, 1)
    # Add test member
    member_id = register_member("Borrow Tester", "borrowtest_unique@test.com", "8888888888")
    # Issue
    result = issue_book(book_id, member_id)
    assert result == True, "Should issue book successfully"
    # Get record
    record = run_query(
        "SELECT record_id FROM borrow_records WHERE book_id=? AND member_id=?",
        (book_id, member_id), fetch="one"
    )
    assert record is not None, "Borrow record should exist"
    # Return
    result2 = return_book(record["record_id"])
    assert result2 == True, "Should return book successfully"
    print("  ✔ test_issue_and_return_book passed")


def test_rag_known_question():
    result = generate_answer("How many books can I borrow?")
    assert result["found"] == True, "Should find answer in documents"
    assert "3" in result["answer"] or "borrow" in result["answer"].lower()
    print("  ✔ test_rag_known_question passed")


def test_rag_unknown_question():
    result = generate_answer("What is the price of a spaceship on Mars?")
    assert result["found"] == False, "Should not find irrelevant answer"
    print("  ✔ test_rag_unknown_question passed")


def test_rag_library_hours():
    result = generate_answer("What are the library opening hours?")
    assert result["found"] == True
    print("  ✔ test_rag_library_hours passed")


def test_rag_fine_question():
    result = generate_answer("What is the fine for overdue books?")
    assert result["found"] == True
    print("  ✔ test_rag_fine_question passed")


def run_all_tests():
    print(f"\n{'='*50}")
    print("  RUNNING ALL TESTS")
    print(f"{'='*50}")
    tests = [
        test_database_initialized,
        test_search_books,
        test_search_books_no_result,
        test_register_member,
        test_register_duplicate_member,
        test_issue_and_return_book,
        test_rag_known_question,
        test_rag_unknown_question,
        test_rag_library_hours,
        test_rag_fine_question,
    ]
    passed = 0
    failed = 0
    for test in tests:
        try:
            test()
            passed += 1
        except Exception as e:
            print(f"  ✗ {test.__name__} FAILED: {e}")
            failed += 1

    print(f"\n{'='*50}")
    print(f"  Results: {passed} passed, {failed} failed out of {len(tests)}")
    print(f"{'='*50}\n")


if __name__ == "__main__":
    run_all_tests()
