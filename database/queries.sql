-- ==========================================
-- QUERIES FOR LIBRARY SYSTEM (15 EXAMPLES)
-- ==========================================

-- ------------------------------------------
-- GRUNDLÄGGANDE QUERIES (5 st)
-- ------------------------------------------

-- 1. Get all books sorted by title
SELECT
    id,
    title,
    author,
    category,
    available_copies,
    total_copies
FROM books
ORDER BY title;

-- 2. Get all members who became members during 2024
SELECT
    id,
    first_name,
    last_name,
    email,
    membership_date
FROM members
WHERE membership_date >= DATE '2024-01-01'
  AND membership_date < DATE '2025-01-01'
ORDER BY membership_date;

-- 3. Get all books in category 'Fiction'
SELECT
    id,
    title,
    author,
    category
FROM books
WHERE category = 'Fiction'
ORDER BY title;

-- 4. Get all active loans (not returned)
SELECT
    id,
    book_id,
    member_id,
    loan_date,
    due_date
FROM loans
WHERE return_date IS NULL
ORDER BY due_date;

-- 5. Get all books that have an ISBN set
SELECT
    id,
    title,
    author,
    isbn
FROM books
WHERE isbn IS NOT NULL
ORDER BY title;


-- ------------------------------------------
-- JOIN-QUERIES (5 st)
-- ------------------------------------------

-- 6. Show all loans with book title and member name
SELECT
    l.id AS loan_id,
    b.title AS book_title,
    m.first_name || ' ' || m.last_name AS member_name,
    l.loan_date,
    l.due_date,
    l.return_date
FROM loans AS l
JOIN books AS b ON l.book_id = b.id
JOIN members AS m ON l.member_id = m.id
ORDER BY l.loan_date DESC;

-- 7. Show all books a specific member has borrowed
-- Example: filter by member email (change the email as needed)
SELECT
    b.id AS book_id,
    b.title,
    b.author,
    l.loan_date,
    l.due_date,
    l.return_date
FROM loans AS l
JOIN books AS b ON l.book_id = b.id
JOIN members AS m ON l.member_id = m.id
WHERE m.email = 'anna.svensson@example.com'
ORDER BY l.loan_date DESC;

-- 8. Show all members who have borrowed books by a specific author
-- Example: author = 'George Orwell'
SELECT DISTINCT
    m.id,
    m.first_name,
    m.last_name,
    m.email
FROM loans AS l
JOIN books AS b ON l.book_id = b.id
JOIN members AS m ON l.member_id = m.id
WHERE b.author = 'George Orwell'
ORDER BY m.last_name, m.first_name;

-- 9. Show books that have never been loaned
SELECT
    b.id,
    b.title,
    b.author,
    b.category
FROM books AS b
LEFT JOIN loans AS l ON l.book_id = b.id
WHERE l.id IS NULL
ORDER BY b.title;

-- 10. Show members who do not have any active loans
SELECT
    m.id,
    m.first_name,
    m.last_name,
    m.email
FROM members AS m
LEFT JOIN loans AS l
    ON l.member_id = m.id
    AND l.return_date IS NULL
WHERE l.id IS NULL
ORDER BY m.last_name, m.first_name;


-- ------------------------------------------
-- AGGREGERING OCH ANALYS (5 st)
-- ------------------------------------------

-- 11. Count number of books per category
SELECT
    COALESCE(category, 'Unknown') AS category,
    COUNT(*) AS book_count
FROM books
GROUP BY COALESCE(category, 'Unknown')
ORDER BY book_count DESC;

-- 12. Find the 5 most popular books (most loans)
SELECT
    b.id,
    b.title,
    b.author,
    COUNT(l.id) AS loan_count
FROM loans AS l
JOIN books AS b ON l.book_id = b.id
GROUP BY b.id, b.title, b.author
ORDER BY loan_count DESC
LIMIT 5;

-- 13. Show members with at least 2 loans (top heavy users)
SELECT
    m.id,
    m.first_name,
    m.last_name,
    m.email,
    COUNT(l.id) AS loan_count
FROM loans AS l
JOIN members AS m ON l.member_id = m.id
GROUP BY m.id, m.first_name, m.last_name, m.email
HAVING COUNT(l.id) >= 2
ORDER BY loan_count DESC
LIMIT 5;


-- 14. Calculate average number of days between loan date and return date
-- Only for loans that have been returned
SELECT
    AVG((return_date - loan_date)) AS avg_loan_days
FROM loans
WHERE return_date IS NOT NULL;



-- 15. Show how many books are currently overdue
-- (due_date passed and not returned)
SELECT
    COUNT(*) AS overdue_loans_count
FROM loans
WHERE return_date IS NULL
  AND due_date < CURRENT_DATE;
