-- ============================================================
--  AI Library Management System
--  Author : Akanksha Sudabattula
--  File   : schema.sql — Database design + sample data
-- ============================================================

-- ── TABLE 1: categories ─────────────────────────────────────
CREATE TABLE IF NOT EXISTS categories (
    category_id   INTEGER PRIMARY KEY AUTOINCREMENT,
    name          TEXT    NOT NULL UNIQUE,
    description   TEXT
);

-- ── TABLE 2: authors ────────────────────────────────────────
CREATE TABLE IF NOT EXISTS authors (
    author_id     INTEGER PRIMARY KEY AUTOINCREMENT,
    name          TEXT    NOT NULL,
    nationality   TEXT,
    bio           TEXT
);

-- ── TABLE 3: books ──────────────────────────────────────────
CREATE TABLE IF NOT EXISTS books (
    book_id       INTEGER PRIMARY KEY AUTOINCREMENT,
    title         TEXT    NOT NULL,
    author_id     INTEGER NOT NULL,
    category_id   INTEGER NOT NULL,
    isbn          TEXT    UNIQUE,
    publisher     TEXT,
    year          INTEGER,
    total_copies  INTEGER NOT NULL DEFAULT 1,
    available     INTEGER NOT NULL DEFAULT 1,
    FOREIGN KEY (author_id)   REFERENCES authors(author_id),
    FOREIGN KEY (category_id) REFERENCES categories(category_id)
);

-- ── TABLE 4: members ────────────────────────────────────────
CREATE TABLE IF NOT EXISTS members (
    member_id     INTEGER PRIMARY KEY AUTOINCREMENT,
    name          TEXT    NOT NULL,
    email         TEXT    UNIQUE NOT NULL,
    phone         TEXT,
    join_date     TEXT    NOT NULL DEFAULT (DATE('now')),
    is_active     INTEGER NOT NULL DEFAULT 1
);

-- ── TABLE 5: borrow_records ─────────────────────────────────
CREATE TABLE IF NOT EXISTS borrow_records (
    record_id     INTEGER PRIMARY KEY AUTOINCREMENT,
    book_id       INTEGER NOT NULL,
    member_id     INTEGER NOT NULL,
    issue_date    TEXT    NOT NULL DEFAULT (DATE('now')),
    due_date      TEXT    NOT NULL,
    return_date   TEXT,
    status        TEXT    NOT NULL DEFAULT 'borrowed'
                          CHECK(status IN ('borrowed','returned','overdue')),
    FOREIGN KEY (book_id)   REFERENCES books(book_id),
    FOREIGN KEY (member_id) REFERENCES members(member_id)
);

-- ── TABLE 6: library_documents ──────────────────────────────
CREATE TABLE IF NOT EXISTS library_documents (
    doc_id        INTEGER PRIMARY KEY AUTOINCREMENT,
    title         TEXT    NOT NULL,
    content       TEXT    NOT NULL,
    doc_type      TEXT    NOT NULL DEFAULT 'rule'
                          CHECK(doc_type IN ('rule','faq','summary'))
);

-- ============================================================
-- SAMPLE DATA
-- ============================================================

INSERT OR IGNORE INTO categories (name, description) VALUES
('Fiction',        'Novels and short stories'),
('Science',        'Scientific books and journals'),
('Technology',     'Programming, AI, and computing'),
('History',        'World and regional history'),
('Self-Help',      'Personal development books'),
('Mathematics',    'Pure and applied mathematics'),
('Literature',     'Classic and modern literature');

INSERT OR IGNORE INTO authors (name, nationality, bio) VALUES
('George Orwell',       'British',  'Author of 1984 and Animal Farm'),
('Stephen Hawking',     'British',  'Theoretical physicist and author'),
('Yuval Noah Harari',   'Israeli',  'Historian and author of Sapiens'),
('Andrew Ng',           'American', 'AI pioneer and educator'),
('James Clear',         'American', 'Author of Atomic Habits'),
('Agatha Christie',     'British',  'Queen of mystery fiction'),
('Malcolm Gladwell',    'Canadian', 'Author and journalist'),
('Carl Sagan',          'American', 'Astronomer and science communicator'),
('J.K. Rowling',        'British',  'Author of Harry Potter series'),
('Dan Brown',           'American', 'Author of The Da Vinci Code');

INSERT OR IGNORE INTO books (title, author_id, category_id, isbn, publisher, year, total_copies, available) VALUES
('1984',                          1, 1, '978-0451524935', 'Signet Classic',      1949, 3, 3),
('Animal Farm',                   1, 1, '978-0451526342', 'Signet Classic',      1945, 2, 2),
('A Brief History of Time',       2, 2, '978-0553380163', 'Bantam Books',        1988, 2, 2),
('Sapiens',                       3, 4, '978-0062316097', 'Harper Perennial',    2015, 3, 3),
('Machine Learning Yearning',     4, 3, '978-0999579701', 'deeplearning.ai',     2018, 2, 2),
('Atomic Habits',                 5, 5, '978-0735211292', 'Avery Publishing',    2018, 3, 3),
('Murder on the Orient Express',  6, 1, '978-0062693662', 'HarperCollins',       1934, 2, 2),
('The Tipping Point',             7, 5, '978-0316346627', 'Back Bay Books',      2000, 2, 2),
('Cosmos',                        8, 2, '978-0345539434', 'Ballantine Books',    1980, 2, 2),
('Harry Potter and the Sorcerer', 9, 1, '978-0439708180', 'Scholastic',          1997, 4, 4),
('The Da Vinci Code',            10, 1, '978-0307474278', 'Anchor Books',        2003, 3, 3),
('The Grand Design',              2, 2, '978-0553840926', 'Bantam Books',        2010, 2, 2),
('Homo Deus',                     3, 4, '978-0062464316', 'Harper Perennial',    2017, 2, 2),
('Outliers',                      7, 5, '978-0316017930', 'Back Bay Books',      2008, 2, 2),
('Deep Learning',                 4, 3, '978-0262035613', 'MIT Press',           2016, 2, 2);

INSERT OR IGNORE INTO members (name, email, phone, join_date, is_active) VALUES
('Akanksha Sudabattula', 'akanksha@email.com',  '9876543210', '2024-01-15', 1),
('Rahul Sharma',         'rahul@email.com',     '9876543211', '2024-02-10', 1),
('Priya Patel',          'priya@email.com',     '9876543212', '2024-02-20', 1),
('Arjun Reddy',          'arjun@email.com',     '9876543213', '2024-03-05', 1),
('Sneha Gupta',          'sneha@email.com',     '9876543214', '2024-03-15', 1),
('Vikram Singh',         'vikram@email.com',    '9876543215', '2024-04-01', 1),
('Ananya Krishnan',      'ananya@email.com',    '9876543216', '2024-04-10', 1),
('Rohan Mehta',          'rohan@email.com',     '9876543217', '2024-05-01', 1),
('Divya Nair',           'divya@email.com',     '9876543218', '2024-05-15', 1),
('Kiran Rao',            'kiran@email.com',     '9876543219', '2024-06-01', 0);

INSERT OR IGNORE INTO borrow_records (book_id, member_id, issue_date, due_date, return_date, status) VALUES
(1,  1, '2025-01-01', '2025-01-15', '2025-01-14', 'returned'),
(3,  2, '2025-01-05', '2025-01-19', '2025-01-18', 'returned'),
(5,  3, '2025-02-01', '2025-02-15', NULL,          'borrowed'),
(6,  4, '2025-02-10', '2025-02-24', '2025-02-22', 'returned'),
(4,  5, '2025-03-01', '2025-03-15', NULL,          'borrowed'),
(7,  6, '2025-03-10', '2025-03-24', '2025-03-23', 'returned'),
(10, 7, '2025-04-01', '2025-04-15', NULL,          'borrowed'),
(2,  8, '2025-04-10', '2025-04-24', '2025-04-20', 'returned'),
(8,  1, '2025-05-01', '2025-05-15', NULL,          'overdue'),
(11, 2, '2025-05-10', '2025-05-24', NULL,          'overdue'),
(1,  3, '2025-06-01', '2025-06-15', NULL,          'borrowed'),
(6,  5, '2025-06-05', '2025-06-19', NULL,          'borrowed'),
(4,  7, '2025-06-10', '2025-06-24', NULL,          'borrowed'),
(9,  4, '2025-06-12', '2025-06-26', NULL,          'borrowed'),
(15, 6, '2025-06-15', '2025-06-29', NULL,          'borrowed');

INSERT OR IGNORE INTO library_documents (title, content, doc_type) VALUES
('Borrowing Rules',
 'Members can borrow a maximum of 3 books at a time. The borrowing period is 14 days. Books can be renewed once for an additional 7 days if no other member has requested the book. Overdue books incur a fine of Rs 2 per day. Members with more than 2 overdue books will have their borrowing privileges suspended.',
 'rule'),
('Membership Rules',
 'Membership is free for all students and staff. Members must provide a valid ID and contact information during registration. Membership must be renewed every year. Lost library cards must be reported immediately. Members are responsible for any damage to borrowed books.',
 'rule'),
('Library Hours and Access',
 'The library is open Monday to Friday from 8 AM to 8 PM, and Saturday from 9 AM to 5 PM. The library is closed on Sundays and public holidays. Silent study areas are available on the first floor. Group study rooms can be booked 24 hours in advance at the front desk.',
 'rule'),
('FAQ - General',
 'Q: How do I register as a member? A: Visit the library front desk with your ID card and fill out the registration form. Q: Can I renew my books online? A: Yes, log in to the library portal and click renew on your borrowed books. Q: What happens if I lose a book? A: You must pay the replacement cost of the book plus a processing fee of Rs 50.',
 'faq'),
('FAQ - Borrowing',
 'Q: How many books can I borrow? A: You can borrow up to 3 books at a time. Q: What is the borrowing period? A: Books are issued for 14 days. Q: Can I return books early? A: Yes, you can return books any time before the due date. Q: How do I check my due dates? A: You can check due dates at the front desk or through the library portal.',
 'faq'),
('Book Summary - 1984',
 '1984 by George Orwell is a dystopian novel set in a totalitarian society ruled by Big Brother. The story follows Winston Smith, a low-ranking member of the ruling Party, who begins to question the regime. The book explores themes of surveillance, propaganda, and the destruction of individual freedom. It remains one of the most influential political novels ever written.',
 'summary'),
('Book Summary - Sapiens',
 'Sapiens by Yuval Noah Harari traces the history of humankind from the Stone Age to the present day. The book explores how Homo sapiens came to dominate the planet through cognitive, agricultural, and scientific revolutions. It examines how shared myths and stories bind human societies together. The book challenges many assumptions about progress and happiness.',
 'summary');
