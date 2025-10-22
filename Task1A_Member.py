
from typing import Tuple

class Member:
    def __init__(self, name: str, member_id: str):
        if not name:
            raise ValueError("Name cannot be empty at creation.")
        self.__name = name
        self.__member_id = member_id
        self.__borrowed_books = []

    @property
    def name(self) -> str:
        """Get the member's name."""
        return self.__name

    @name.setter
    def name(self, new_name: str):
        """Set the member's name (disallow empty string)."""
        if not new_name:
            raise ValueError("Name cannot be empty.")
        self.__name = new_name

    @property
    def member_id(self) -> str:
        """Read-only access to the member ID."""
        return self.__member_id

    @property
    def borrowed_books(self) -> Tuple[str, ...]:
        """Return an immutable view of borrowed books (tuple)."""
        return tuple(self.__borrowed_books)

    def borrow_book(self, book_name: str):
        """Borrow a book (append to internal list)."""
        if not isinstance(book_name, str) or not book_name.strip():
            raise ValueError("Book name must be a non-empty string.")
        self.__borrowed_books.append(book_name.strip())
        print(f"[Member] {self.__name} borrowed '{book_name.strip()}'.")

    def return_book(self, book_name: str):
        """Return a borrowed book if present; otherwise notify user."""
        try:
            self.__borrowed_books.remove(book_name)
            print(f"[Member] {self.__name} returned '{book_name}'.")
        except ValueError:
            print(f"[Member] {self.__name} does not have '{book_name}' borrowed.")

    def show_info(self):
        """Print the member's info and list of borrowed books."""
        print(f"Member Name : {self.__name}")
        print(f"Member ID   : {self.__member_id}")
        if self.__borrowed_books:
            print("Borrowed Books:")
            for i, b in enumerate(self.__borrowed_books, start=1):
                print(f"  {i}. {b}")
        else:
            print("Borrowed Books: None")


def demo():
    print("=== Task 1A Demo (Member) ===")
    m = Member("Jane Doe", "M001")
    m.borrow_book("Python 101")
    m.borrow_book("Algorithms Unlocked")
    m.show_info()
    print("\nBorrowed books (external view):", m.borrowed_books)
    print("\nAttempting to externally modify borrowed_books (should fail)...")
    try:
        m.borrowed_books.append("Hacking 101")  # tuple has no append
    except Exception as e:
        print("  External modification prevented:", type(e).__name__, "-", e)
    print("\nReturning a book...")
    m.return_book("Python 101")
    m.show_info()
    print("\nAttempting invalid operations...")
    try:
        m.name = ""  # invalid
    except Exception as e:
        print("  Name change prevented:", type(e).__name__, "-", e)
    try:
        m.borrow_book("")  # invalid book name
    except Exception as e:
        print("  Invalid borrow prevented:", type(e).__name__, "-", e)

if __name__ == '__main__':
    demo()
