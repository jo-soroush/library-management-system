-- ============================
-- TEST DATA FOR LIBRARY SYSTEM
-- ============================
BEGIN;

-- Rensa tabeller innan insättning av testdata
TRUNCATE TABLE 
    loans,
    book_metadata,
    books,
    members
RESTART IDENTITY CASCADE;

-- 1) BOOKS (minst 15 böcker)
INSERT INTO books (title, author, isbn, publication_year, category, total_copies, available_copies)
VALUES
    ('Harry Potter and the Philosopher''s Stone', 'J.K. Rowling', '9780747532699', 1997, 'Fantasy', 5, 3),
    ('The Hobbit', 'J.R.R. Tolkien', '9780261103344', 1937, 'Fantasy', 4, 1),
    ('1984', 'George Orwell', '9780451524935', 1949, 'Dystopian', 3, 0),
    ('To Kill a Mockingbird', 'Harper Lee', '9780061120084', 1960, 'Classic', 2, 1),
    ('The Great Gatsby', 'F. Scott Fitzgerald', '9780743273565', 1925, 'Classic', 3, 2),
    ('Pride and Prejudice', 'Jane Austen', '9780141439518', 1813, 'Romance', 2, 1),
    ('The Catcher in the Rye', 'J.D. Salinger', '9780316769488', 1951, 'Classic', 2, 2),
    ('The Girl with the Dragon Tattoo', 'Stieg Larsson', '9780307454546', 2005, 'Crime', 4, 4),
    ('The Da Vinci Code', 'Dan Brown', '9780307474278', 2003, 'Thriller', 3, 1),
    ('The Alchemist', 'Paulo Coelho', '9780061122415', 1988, 'Fiction', 3, 2),
    ('Sapiens: A Brief History of Humankind', 'Yuval Noah Harari', '9780062316097', 2011, 'Non-fiction', 2, 1),
    ('Educated', 'Tara Westover', '9780399590504', 2018, 'Biography', 2, 2),
    ('The Martian', 'Andy Weir', '9780553418026', 2011, 'Science Fiction', 3, 1),
    ('Becoming', 'Michelle Obama', '9781524763138', 2018, 'Biography', 2, 2),
    ('A Man Called Ove', 'Fredrik Backman', '9781476738024', 2012, 'Fiction', 4, 3);

-- Antagande: IDs för böcker blir 1..15 i samma ordning som ovan.


-- 2) MEMBERS (minst 10 medlemmar)
INSERT INTO members (first_name, last_name, email, phone, membership_date)
VALUES
    ('Anna',   'Svensson',  'anna.svensson@example.com',   '070-1111111', '2023-01-15'),
    ('Erik',   'Johansson', 'erik.johansson@example.com',  '070-2222222', '2023-03-10'),
    ('Maria',  'Lind',      'maria.lind@example.com',      '070-3333333', '2023-05-05'),
    ('Johan',  'Karlsson',  'johan.karlsson@example.com',  '070-4444444', '2023-09-20'),
    ('Sara',   'Berg',      'sara.berg@example.com',       '070-5555555', '2024-01-02'),
    ('Daniel', 'Olsson',    'daniel.olsson@example.com',   '070-6666666', '2024-02-18'),
    ('Emma',   'Nilsson',   'emma.nilsson@example.com',    '070-7777777', '2024-03-25'),
    ('Peter',  'Andersson', 'peter.andersson@example.com', '070-8888888', '2024-04-10'),
    ('Lina',   'Gustafsson','lina.gustafsson@example.com', '070-9999999', '2024-05-01'),
    ('Oscar',  'Holm',      'oscar.holm@example.com',      '070-1010101', '2024-06-15');

-- Antagande: IDs för medlemmar blir 1..10 i samma ordning som ovan.


-- 3) LOANS (minst 20 lån: aktiva, återlämnade, försenade)

-- Kommentar:
-- loan_date: när boken lånades
-- due_date: ska lämnas tillbaka
-- return_date: NULL = fortfarande aktiv
-- Några lån med due_date i det förflutna och return_date = NULL → försenade.

INSERT INTO loans (book_id, member_id, loan_date, due_date, return_date)
VALUES
    -- Returned on time
    (1, 1, '2024-01-05', '2024-01-26', '2024-01-20'),
    (2, 2, '2024-01-10', '2024-01-31', '2024-01-29'),
    (4, 3, '2024-02-01', '2024-02-22', '2024-02-20'),
    (5, 4, '2024-02-15', '2024-03-07', '2024-03-05'),
    (10, 5, '2024-03-01', '2024-03-22', '2024-03-18'),

    -- Returned late (return_date > due_date)
    (3, 6, '2024-01-12', '2024-02-02', '2024-02-10'),
    (6, 7, '2024-03-10', '2024-03-31', '2024-04-05'),
    (9, 8, '2024-04-05', '2024-04-26', '2024-05-02'),

    -- Active loans (not yet returned, due date in future relative to loan_date)
    (8, 9,  '2024-09-01', '2024-09-22', NULL),
    (11, 10,'2024-09-10', '2024-10-01', NULL),
    (12, 1, '2024-09-15', '2024-10-06', NULL),
    (13, 2, '2024-09-20', '2024-10-11', NULL),
    (14, 3, '2024-10-01', '2024-10-22', NULL),

    -- Overdue loans (due_date i det förflutna, return_date = NULL)
    (3, 4,  '2024-04-01', '2024-04-22', NULL),
    (1, 5,  '2024-04-10', '2024-05-01', NULL),
    (2, 6,  '2024-05-05', '2024-05-26', NULL),
    (5, 7,  '2024-05-15', '2024-06-05', NULL),

    -- A few extra mixed loans
    (7, 8,  '2024-06-01', '2024-06-22', '2024-06-25'),  -- late
    (15, 9, '2024-06-10', '2024-07-01', '2024-06-30'),  -- on time
    (13, 10,'2024-07-01', '2024-07-22', NULL),          -- active
    (9, 1,  '2024-08-01', '2024-08-22', '2024-08-21');  -- on time


-- 4) BOOK_METADATA (optional advanced table with JSONB + ARRAY)

INSERT INTO book_metadata (book_id, tags, extra_info, rating)
VALUES
    (1,  ARRAY['Fantasy','Magic','Young Adult'],  '{"pages": 320, "language": "English"}', 4.8),
    (2,  ARRAY['Fantasy','Adventure'],            '{"pages": 310, "language": "English"}', 4.7),
    (3,  ARRAY['Dystopian','Classic'],            '{"pages": 328, "language": "English"}', 4.6),
    (8,  ARRAY['Crime','Thriller','Nordic'],      '{"pages": 465, "language": "Swedish"}', 4.5),
    (15, ARRAY['Fiction','Swedish'],              '{"pages": 368, "language": "Swedish"}', 4.4);

COMMIT;