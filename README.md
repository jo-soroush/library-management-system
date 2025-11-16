Library Management System

A simple school project for learning databases, SQL, and Python.

This system can manage books, members, and loans.
It uses PostgreSQL as the database and SQLAlchemy in Python.

Features
✔ Book Management

Show all books

Search book by title or author

Add a new book

Show available books (copies > 0)

✔ Member Management

Show all members

Search member by name or email

Add a new member

✔ Loan Management

Register a new loan

Register a return

Show all active loans

Show overdue loans

✔ Statistics & Reports

Most borrowed books

Member with most loans

Library overview (total books, members, active loans)

🗄 Database

The system uses three main tables:

books

members

loans

And one optional advanced table:

book_metadata (with JSONB and ARRAY fields)

You can find all database structure in:
database/schema.sql

You can insert example data using:
database/testdata.sql

You can test SQL queries using:
database/queries.sql


Requirements

You need:

Python 3.10+

PostgreSQL 14+

A virtual environment (recommended)

Install dependencies:
pip install -r requirements.txt



Setup
1. Create the PostgreSQL database

In pgAdmin or terminal:
CREATE DATABASE library_db;

2. Run schema

In pgAdmin:

Open schema.sql

Run the script

3. Insert test data

Open testdata.sql and run it.

This will add:

15 books

10 members

20 loans

4. Update database settings in Python

In database.py, change username, password, and database name if needed:
DATABASE_URL = "postgresql://postgres:CHANGE_ME@localhost:5432/library_db"

Run the Program

In terminal:
python src/main.py

You will see the main menu:
1. Book Management
2. Member Management
3. Loan Management
4. Statistics & Reports
0. Exit

Project Structure

Databassystem/
│
├── database/
│   ├── schema.sql
│   ├── testdata.sql
│   └── queries.sql
│
├── src/
│   ├── main.py
│   ├── database.py
│   ├── book_manager.py
│   ├── member_manager.py
│   ├── loan_manager.py
│   └── stats_manager.py
│
├── requirements.txt
└── README.md



Group Work

This project can be shared with group members.
Other students can:

Clone the GitHub repo

Change the files

Run the program

Run SQL scripts in pgAdmin



Notes

All data is stored in PostgreSQL

SQL scripts can be run safely many times

Test data resets automatically because of TRUNCATE ... RESTART IDENTITY

The program is written with simple Python and simple menus


