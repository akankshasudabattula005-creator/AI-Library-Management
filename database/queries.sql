-- ============================================================
--  AI Library Management System
--  File   : database/queries.sql
--  Author : Akanksha Sudabattula
--  Purpose: Useful SQL queries for library operations
-- ============================================================

-- ── 1. Available Books ──────────────────────────────────────
SELECT b.book_id, b.title, a.name AS author, c.name AS category,
       b.available, b.total_copies
FROM books b
JOIN authors    a ON b.author_id   = a.author_id
JOIN categories c ON b.category_id = c.category_id
WHERE b.available > 0
ORDER BY b.title;

-- ── 2. Overdue Books ────────────────────────────────────────
SELECT br.record_id, b.title, m.name AS member, m.phone,
       br.due_date,
       (julianday(DATE('now')) - julianday(br.due_date)) AS days_overdue,
       CAST((julianday(DATE('now')) - julianday(br.due_date)) * 2 AS INTEGER) AS fine_rs
FROM borrow_records br
JOIN books   b ON br.book_id   = b.book_id
JOIN members m ON br.member_id = m.member_id
WHERE br.status = 'overdue'
ORDER BY days_overdue DESC;

-- ── 3. Popular Books (most borrowed) ────────────────────────
SELECT b.title, a.name AS author, c.name AS category,
       COUNT(*) AS total_borrows
FROM borrow_records br
JOIN books      b ON br.book_id   = b.book_id
JOIN authors    a ON b.author_id  = a.author_id
JOIN categories c ON b.category_id = c.category_id
GROUP BY br.book_id
ORDER BY total_borrows DESC
LIMIT 10;

-- ── 4. Member Borrowing History ─────────────────────────────
SELECT m.name AS member, m.email,
       b.title, br.issue_date, br.due_date,
       br.return_date, br.status
FROM borrow_records br
JOIN members m ON br.member_id = m.member_id
JOIN books   b ON br.book_id   = b.book_id
ORDER BY m.name, br.issue_date DESC;

-- ── 5. Monthly Borrowing Trend ──────────────────────────────
SELECT strftime('%Y-%m', issue_date) AS month,
       COUNT(*) AS total_borrowed
FROM borrow_records
GROUP BY month
ORDER BY month;

-- ── 6. Books by Category ────────────────────────────────────
SELECT c.name AS category, COUNT(*) AS total_books,
       SUM(b.available) AS available_copies
FROM books b
JOIN categories c ON b.category_id = c.category_id
GROUP BY c.category_id
ORDER BY total_books DESC;

-- ── 7. Active Members with Current Borrows ──────────────────
SELECT m.name, m.email,
       COUNT(*) AS active_borrows
FROM borrow_records br
JOIN members m ON br.member_id = m.member_id
WHERE br.status IN ('borrowed', 'overdue')
GROUP BY m.member_id
ORDER BY active_borrows DESC;

-- ── 8. Library Summary Statistics ───────────────────────────
SELECT
    (SELECT COUNT(*)        FROM books)                              AS total_titles,
    (SELECT SUM(total_copies) FROM books)                            AS total_copies,
    (SELECT SUM(available)  FROM books)                              AS available_copies,
    (SELECT COUNT(*)        FROM members WHERE is_active = 1)        AS active_members,
    (SELECT COUNT(*)        FROM borrow_records WHERE status = 'borrowed') AS currently_borrowed,
    (SELECT COUNT(*)        FROM borrow_records WHERE status = 'overdue')  AS overdue_count;
