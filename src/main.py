from database import init_db
from book_manager import book_menu
from member_manager import member_menu
from loan_manager import loan_menu
from statistics_manager import statistics_menu


def show_menu() -> None:
    """Show main menu."""
    print("\n" + "=" * 50)
    print("    LIBRARY MANAGEMENT SYSTEM")
    print("=" * 50)
    print("1. Book Management")
    print("2. Member Management")
    print("3. Loan Management")
    print("4. Statistics & Reports")
    print("0. Exit")
    print("-" * 50)


def main() -> None:
    """Main program loop."""
    init_db()

    while True:
        show_menu()
        choice = input("Choose option (0-4): ").strip()

        if choice == "0":
            print("Goodbye!")
            break
        elif choice == "1":
            book_menu()
        elif choice == "2":
            member_menu()
        elif choice == "3":
            loan_menu()
        elif choice == "4":
            statistics_menu()
        else:
            print("Invalid choice. Try again.")


if __name__ == "__main__":
    main()
