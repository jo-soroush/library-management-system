from sqlalchemy import func
from sqlalchemy.orm import Session

from database import SessionLocal
from models import Book, Member, Loan


def _get_session() -> Session:
    return SessionLocal()


def show_top_borrowed_books(limit: int = 5) -> None:
    """Show the most borrowed books."""
    session = _get_session()
    try:
        rows = (
            session.query(
                Book.id,
                Book.title,
                Book.author,
                func.count(Loan.id).label("loan_count"),
            )
            .join(Loan, Loan.book_id == Book.id)
            .group_by(Book.id, Book.title, Book.author)
            .order_by(func.count(Loan.id).desc())
            .limit(limit)
            .all()
        )

        if not rows:
            print("No loans found.")
            return

        print(f"\nTop {len(rows)} most borrowed books:")
        for row in rows:
            print(
                f"- [{row.id}] {row.title} by {row.author} "
                f"({row.loan_count} loans)"
            )
    finally:
        session.close()


def show_member_with_most_loans() -> None:
    """Show member(s) with the highest number of loans."""
    session = _get_session()
    try:
        subquery = (
            session.query(
                Member.id.label("member_id"),
                Member.first_name.label("first_name"),
                Member.last_name.label("last_name"),
                func.count(Loan.id).label("loan_count"),
            )
            .join(Loan, Loan.member_id == Member.id)
            .group_by(Member.id, Member.first_name, Member.last_name)
            .subquery()
        )

        max_row = (
            session.query(func.max(subquery.c.loan_count))
            .scalar()
        )

        if max_row is None:
            print("No loans found.")
            return

        rows = (
            session.query(subquery)
            .filter(subquery.c.loan_count == max_row)
            .all()
        )

        print("\nMember(s) with most loans:")
        for row in rows:
            full_name = f"{row.first_name} {row.last_name}"
            print(f"- [{row.member_id}] {full_name} ({row.loan_count} loans)")
    finally:
        session.close()


def show_library_overview() -> None:
    """Show overview: total books, members, active loans."""
    session = _get_session()
    try:
        total_books = session.query(func.count(Book.id)).scalar() or 0
        total_members = session.query(func.count(Member.id)).scalar() or 0
        active_loans = (
            session.query(func.count(Loan.id))
            .filter(Loan.return_date.is_(None))
            .scalar()
            or 0
        )

        print("\nLibrary overview:")
        print(f"- Total books: {total_books}")
        print(f"- Total members: {total_members}")
        print(f"- Active loans: {active_loans}")
    finally:
        session.close()


def statistics_menu() -> None:
    """Statistics & reports menu."""
    while True:
        print("\n" + "-" * 40)
        print("STATISTICS & REPORTS")
        print("-" * 40)
        print("1. Show most borrowed books")
        print("2. Show member with most loans")
        print("3. Show library overview")
        print("0. Back to main menu")

        choice = input("Choose option (0-3): ").strip()

        if choice == "0":
            break
        elif choice == "1":
            show_top_borrowed_books()
        elif choice == "2":
            show_member_with_most_loans()
        elif choice == "3":
            show_library_overview()
        else:
            print("Invalid choice. Try again.")
