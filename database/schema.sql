-- Optional: create database (run in postgres or pgAdmin, not inside the same db)
-- CREATE DATABASE library_db;

-- TABLE: books
CREATE TABLE IF NOT EXISTS books (
    id SERIAL PRIMARY KEY,
    title VARCHAR NOT NULL,
    author VARCHAR NOT NULL,
    isbn VARCHAR UNIQUE,
    publication_year INTEGER,
    category VARCHAR,
    total_copies INTEGER NOT NULL DEFAULT 1,
    available_copies INTEGER NOT NULL DEFAULT 1,
    created_at TIMESTAMP NOT NULL DEFAULT CURRENT_TIMESTAMP,
    CHECK (available_copies >= 0)
);

-- TABLE: members
CREATE TABLE IF NOT EXISTS members (
    id SERIAL PRIMARY KEY,
    first_name VARCHAR NOT NULL,
    last_name VARCHAR NOT NULL,
    email VARCHAR NOT NULL UNIQUE,
    phone VARCHAR,
    membership_date DATE NOT NULL DEFAULT CURRENT_DATE,
    created_at TIMESTAMP NOT NULL DEFAULT CURRENT_TIMESTAMP
);

-- TABLE: loans
CREATE TABLE IF NOT EXISTS loans (
    id SERIAL PRIMARY KEY,
    book_id INTEGER NOT NULL,
    member_id INTEGER NOT NULL,
    loan_date DATE NOT NULL DEFAULT CURRENT_DATE,
    due_date DATE NOT NULL,
    return_date DATE,
    created_at TIMESTAMP NOT NULL DEFAULT CURRENT_TIMESTAMP,
    CONSTRAINT fk_loans_book
        FOREIGN KEY (book_id) REFERENCES books(id) ON DELETE CASCADE,
    CONSTRAINT fk_loans_member
        FOREIGN KEY (member_id) REFERENCES members(id) ON DELETE CASCADE,
    CONSTRAINT ck_loans_due_after_loan
        CHECK (due_date > loan_date)
);

-- TABLE: book_metadata (advanced table with JSONB and ARRAY)
CREATE TABLE IF NOT EXISTS book_metadata (
    id SERIAL PRIMARY KEY,
    book_id INTEGER NOT NULL,
    tags TEXT[] DEFAULT '{}',
    extra_info JSONB,
    rating NUMERIC(3,1),
    created_at TIMESTAMP NOT NULL DEFAULT CURRENT_TIMESTAMP,
    CONSTRAINT fk_book_metadata_book
        FOREIGN KEY (book_id) REFERENCES books(id) ON DELETE CASCADE
);

-- Indexes for performance
CREATE INDEX IF NOT EXISTS idx_books_isbn ON books (isbn);
CREATE INDEX IF NOT EXISTS idx_books_category ON books (category);
CREATE INDEX IF NOT EXISTS idx_members_email ON members (email);
CREATE INDEX IF NOT EXISTS idx_loans_book_id ON loans (book_id);
CREATE INDEX IF NOT EXISTS idx_loans_member_id ON loans (member_id);
CREATE INDEX IF NOT EXISTS idx_loans_due_date ON loans (due_date);

-- Advanced indexes for book_metadata
CREATE INDEX IF NOT EXISTS idx_book_metadata_book_id ON book_metadata (book_id);
CREATE INDEX IF NOT EXISTS idx_book_metadata_tags ON book_metadata USING GIN (tags);
CREATE INDEX IF NOT EXISTS idx_book_metadata_extra_info ON book_metadata USING GIN (extra_info);
