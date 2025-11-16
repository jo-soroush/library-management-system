from typing import Optional

from sqlalchemy.exc import IntegrityError
from sqlalchemy.orm import Session

from database import SessionLocal
from models import Member


def _get_session() -> Session:
    return SessionLocal()


def list_all_members() -> None:
    """Print all members."""
    session = _get_session()
    try:
        members = (
            session.query(Member)
            .order_by(Member.last_name, Member.first_name)
            .all()
        )
        if not members:
            print("No members found.")
            return

        print("\nAll members:")
        for member in members:
            full_name = f"{member.first_name} {member.last_name}"
            print(
                f"- [{member.id}] {full_name} | email: {member.email} | "
                f"phone: {member.phone or 'N/A'} | "
                f"member since: {member.membership_date}"
            )
    finally:
        session.close()


def search_members() -> None:
    """Search members by name or email."""
    term = input("Enter search term (name or email): ").strip()
    if not term:
        print("Empty search term.")
        return

    session = _get_session()
    try:
        pattern = f"%{term}%"
        members = (
            session.query(Member)
            .filter(
                (Member.first_name.ilike(pattern))
                | (Member.last_name.ilike(pattern))
                | (Member.email.ilike(pattern))
            )
            .order_by(Member.last_name, Member.first_name)
            .all()
        )

        if not members:
            print("No members matched your search.")
            return

        print(f"\nSearch results for '{term}':")
        for member in members:
            full_name = f"{member.first_name} {member.last_name}"
            print(
                f"- [{member.id}] {full_name} | email: {member.email} | "
                f"phone: {member.phone or 'N/A'} | "
                f"member since: {member.membership_date}"
            )
    finally:
        session.close()


def add_member() -> None:
    """Add a new member."""
    print("\nAdd new member")
    first_name = input("First name (required): ").strip()
    last_name = input("Last name (required): ").strip()
    email = input("Email (required, must be unique): ").strip()
    phone = input("Phone (optional): ").strip()

    if not first_name or not last_name or not email:
        print("First name, last name and email are required.")
        return

    session = _get_session()
    try:
        member = Member(
            first_name=first_name,
            last_name=last_name,
            email=email,
            phone=phone or None,
        )
        session.add(member)
        session.commit()
        session.refresh(member)
        full_name = f"{member.first_name} {member.last_name}"
        print(f"Member added with id {member.id} ({full_name}).")
    except IntegrityError:
        session.rollback()
        print("Error: Email must be unique. A member with this email already exists.")
    except Exception as exc:
        session.rollback()
        print(f"Error adding member: {exc}")
    finally:
        session.close()


def member_menu() -> None:
    """Member management menu."""
    while True:
        print("\n" + "-" * 40)
        print("MEMBER MANAGEMENT")
        print("-" * 40)
        print("1. Show all members")
        print("2. Search member (name or email)")
        print("3. Add new member")
        print("0. Back to main menu")

        choice = input("Choose option (0-3): ").strip()

        if choice == "0":
            break
        elif choice == "1":
            list_all_members()
        elif choice == "2":
            search_members()
        elif choice == "3":
            add_member()
        else:
            print("Invalid choice. Try again.")
