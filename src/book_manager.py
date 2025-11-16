from typing import Optional

from sqlalchemy.exc import IntegrityError
from sqlalchemy.orm import Session

from database import SessionLocal
from models import Book


def _get_session() -> Session:
    return SessionLocal()


def list_all_books() -> None:
    """Print all books."""
    session = _get_session()
    try:
        books = session.query(Book).order_by(Book.title).all()
        if not books:
            print("No books found.")
            return

        print("\nAll books:")
        for book in books:
            print(
                f"- [{book.id}] {book.title} by {book.author} "
                f"(category: {book.category or 'N/A'}, "
                f"available: {book.available_copies}/{book.total_copies})"
            )
    finally:
        session.close()


def list_available_books() -> None:
    """Print all books that have available copies."""
    session = _get_session()
    try:
        books = (
            session.query(Book)
            .filter(Book.available_copies > 0)
            .order_by(Book.title)
            .all()
        )
        if not books:
            print("No available books.")
            return

        print("\nAvailable books:")
        for book in books:
            print(
                f"- [{book.id}] {book.title} by {book.author} "
                f"(available: {book.available_copies})"
            )
    finally:
        session.close()


def search_books() -> None:
    """Search books by title or author."""
    term = input("Enter search term (title or author): ").strip()
    if not term:
        print("Empty search term.")
        return

    session = _get_session()
    try:
        pattern = f"%{term}%"
        books = (
            session.query(Book)
            .filter((Book.title.ilike(pattern)) | (Book.author.ilike(pattern)))
            .order_by(Book.title)
            .all()
        )

        if not books:
            print("No books matched your search.")
            return

        print(f"\nSearch results for '{term}':")
        for book in books:
            print(
                f"- [{book.id}] {book.title} by {book.author} "
                f"(category: {book.category or 'N/A'}, "
                f"available: {book.available_copies}/{book.total_copies})"
            )
    finally:
        session.close()


def _read_int(prompt: str, default: Optional[int] = None) -> Optional[int]:
    value = input(prompt).strip()
    if not value:
        return default
    try:
        return int(value)
    except ValueError:
        print("Invalid number.")
        return None


def add_book() -> None:
    """Add a new book."""
    print("\nAdd new book")
    title = input("Title (required): ").strip()
    author = input("Author (required): ").strip()
    isbn = input("ISBN (optional, must be unique if set): ").strip()
    publication_year = _read_int("Publication year (optional): ")
    category = input("Category/genre (optional): ").strip()
    total_copies = _read_int("Total copies (default 1): ", default=1)

    if not title or not author:
        print("Title and author are required.")
        return

    if total_copies is None or total_copies <= 0:
        print("Total copies must be a positive number.")
        return

    session = _get_session()
    try:
        book = Book(
            title=title,
            author=author,
            isbn=isbn or None,
            publication_year=publication_year,
            category=category or None,
            total_copies=total_copies,
            available_copies=total_copies,
        )
        session.add(book)
        session.commit()
        session.refresh(book)
        print(f"Book added with id {book.id}.")
    except IntegrityError:
        session.rollback()
        print("Error: ISBN must be unique. A book with this ISBN already exists.")
    except Exception as exc:
        session.rollback()
        print(f"Error adding book: {exc}")
    finally:
        session.close()


def book_menu() -> None:
    """Book management menu."""
    while True:
        print("\n" + "-" * 40)
        print("BOOK MANAGEMENT")
        print("-" * 40)
        print("1. Show all books")
        print("2. Search book (title or author)")
        print("3. Add new book")
        print("4. Show available books")
        print("0. Back to main menu")

        choice = input("Choose option (0-4): ").strip()

        if choice == "0":
            break
        elif choice == "1":
            list_all_books()
        elif choice == "2":
            search_books()
        elif choice == "3":
            add_book()
        elif choice == "4":
            list_available_books()
        else:
            print("Invalid choice. Try again.")
