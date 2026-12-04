"""
library_manager.py
A simple example demonstrating Python classes and functions.
"""


# 1. Defining a Class
class Book:
    """Represents a single book in a library."""

    def __init__(self, title: str, author: str, pages: int):
        # Instance attributes
        self.title = title
        self.author = author
        self.pages = pages
        self.is_checked_out = False

    def check_out(self) -> str:
        """Marks the book as checked out if it is available."""
        if self.is_checked_out:
            return f"Sorry, '{self.title}' is already checked out."
        self.is_checked_out = True
        return f"You have checked out '{self.title}'."

    def return_book(self) -> str:
        """Marks the book as returned."""
        self.is_checked_out = False
        return f"Thank you for returning '{self.title}'."

    def get_summary(self) -> str:
        """Returns a formatted string with book details."""
        status = "Checked Out" if self.is_checked_out else "Available"
        return f"'{self.title}' by {self.author} ({self.pages} pages) - [{status}]"


# 2. Standalone Functions
def filter_available_books(book_list: list[Book]) -> list[Book]:
    """Returns a list of books that are currently available."""
    return [book for book in book_list if not book.is_checked_out]


def calculate_total_pages(book_list: list[Book]) -> int:
    """Calculates the sum of pages across a list of books."""
    return sum(book.pages for book in book_list)


# 3. Main Execution Block
if __name__ == "__main__":
    # Create instances (objects) of the Book class
    book1 = Book("The Alchemist", "Paulo Coelho", 208)
    book2 = Book("Atomic Habits", "James Clear", 320)
    book3 = Book("Clean Code", "Robert C. Martin", 464)

    library = [book1, book2, book3]

    # Use class methods
    print(book1.check_out())
    print(book1.check_out())  # Try checking it out again

    print("\n--- All Books ---")
    for book in library:
        print(book.get_summary())

    # Use standalone functions
    available = filter_available_books(library)
    print(f"\nAvailable books count: {len(available)}")
    print(f"Total pages in library: {calculate_total_pages(library)}")
