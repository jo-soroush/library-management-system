from datetime import date, datetime
from typing import Optional

from sqlalchemy.orm import Session
from sqlalchemy.exc import IntegrityError

from database import SessionLocal
from models import Loan, Book, Member


def _get_session() -> Session:
    return SessionLocal()


def _read_int(prompt: str) -> Optional[int]:
    value = input(prompt).strip()
    if not value:
        return None
    try:
        return int(value)
    except ValueError:
        print("Invalid number.")
        return None


def _read_date(prompt: str, default_today: bool = False) -> Optional[date]:
    value = input(prompt).strip()
    if not value:
        if default_today:
            return date.today()
        return None
    try:
        return datetime.strptime(value, "%Y-%m-%d").date()
    except ValueError:
        print("Invalid date format. Use YYYY-MM-DD.")
        return None


def list_active_loans() -> None:
    """Show all active (not returned) loans."""
    session = _get_session()
    try:
        loans = (
            session.query(Loan)
            .filter(Loan.return_date.is_(None))
            .order_by(Loan.due_date)
            .all()
        )
        if not loans:
            print("No active loans.")
            return

        print("\nActive loans:")
        for loan in loans:
            book = loan.book
            member = loan.member
            print(
                f"- Loan [{loan.id}]: '{book.title}' "
                f"to {member.first_name} {member.last_name} | "
                f"loan date: {loan.loan_date}, due date: {loan.due_date}"
            )
    finally:
        session.close()


def list_overdue_loans() -> None:
    """Show overdue loans (due_date passed and not returned)."""
    today = date.today()
    session = _get_session()
    try:
        loans = (
            session.query(Loan)
            .filter(Loan.return_date.is_(None))
            .filter(Loan.due_date < today)
            .order_by(Loan.due_date)
            .all()
        )
        if not loans:
            print("No overdue loans.")
            return

        print("\nOverdue loans:")
        for loan in loans:
            book = loan.book
            member = loan.member
            days_overdue = (today - loan.due_date).days
            print(
                f"- Loan [{loan.id}]: '{book.title}' "
                f"to {member.first_name} {member.last_name} | "
                f"due: {loan.due_date} ({days_overdue} days overdue)"
            )
    finally:
        session.close()


def register_new_loan() -> None:
    """Register a new loan."""
    print("\nRegister new loan")
    book_id = _read_int("Book ID (required): ")
    member_id = _read_int("Member ID (required): ")
    if book_id is None or member_id is None:
        print("Book ID and Member ID are required.")
        return

    loan_date_value = _read_date(
        "Loan date (YYYY-MM-DD, empty = today): ", default_today=True
    )
    if loan_date_value is None:
        print("Loan date is required.")
        return

    due_date_value = _read_date("Due date (YYYY-MM-DD, required): ")
    if due_date_value is None:
        print("Due date is required.")
        return

    if due_date_value <= loan_date_value:
        print("Due date must be after loan date.")
        return

    session = _get_session()
    try:
        book = session.query(Book).get(book_id)
        if book is None:
            print("Error: Book not found.")
            return

        member = session.query(Member).get(member_id)
        if member is None:
            print("Error: Member not found.")
            return

        if book.available_copies <= 0:
            print("Error: No copies available for this book.")
            return

        loan = Loan(
            book_id=book_id,
            member_id=member_id,
            loan_date=loan_date_value,
            due_date=due_date_value,
        )
        book.available_copies -= 1

        session.add(loan)
        session.commit()
        session.refresh(loan)
        print(
            f"Loan [{loan.id}] registered: '{book.title}' "
            f"to {member.first_name} {member.last_name}."
        )
    except IntegrityError as exc:
        session.rollback()
        print(f"Database error when creating loan: {exc}")
    except Exception as exc:
        session.rollback()
        print(f"Error registering loan: {exc}")
    finally:
        session.close()


def register_return() -> None:
    """Register returning a book."""
    print("\nRegister return")
    loan_id = _read_int("Loan ID (required): ")
    if loan_id is None:
        print("Loan ID is required.")
        return

    session = _get_session()
    try:
        loan = session.query(Loan).get(loan_id)
        if loan is None:
            print("Error: Loan not found.")
            return

        if loan.return_date is not None:
            print("This loan is already returned.")
            return

        loan.return_date = date.today()
        book = loan.book
        book.available_copies += 1

        session.commit()
        print(
            f"Loan [{loan.id}] returned. "
            f"Book '{book.title}' is now available: {book.available_copies} copies."
        )
    except Exception as exc:
        session.rollback()
        print(f"Error registering return: {exc}")
    finally:
        session.close()


def loan_menu() -> None:
    """Loan management menu."""
    while True:
        print("\n" + "-" * 40)
        print("LOAN MANAGEMENT")
        print("-" * 40)
        print("1. Register new loan")
        print("2. Register return")
        print("3. Show active loans")
        print("4. Show overdue loans")
        print("0. Back to main menu")

        choice = input("Choose option (0-4): ").strip()

        if choice == "0":
            break
        elif choice == "1":
            register_new_loan()
        elif choice == "2":
            register_return()
        elif choice == "3":
            list_active_loans()
        elif choice == "4":
            list_overdue_loans()
        else:
            print("Invalid choice. Try again.")
