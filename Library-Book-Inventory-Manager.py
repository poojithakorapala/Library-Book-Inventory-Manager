import json
import os


# -----------------------------
# Book Class
# -----------------------------
class Book:
    def __init__(self, book_id, title, author, copies):
        self.book_id = book_id
        self.title = title
        self.author = author
        self.copies = copies
        self.issued = 0

    def to_dict(self):
        return {
            "book_id": self.book_id,
            "title": self.title,
            "author": self.author,
            "copies": self.copies,
            "issued": self.issued
        }

    @staticmethod
    def from_dict(data):
        book = Book(
            data["book_id"],
            data["title"],
            data["author"],
            data["copies"]
        )
        book.issued = data["issued"]
        return book


# -----------------------------
# Library Class
# -----------------------------
class Library:

    FILE_NAME = "library_data.json"

    def __init__(self):
        self.books = {}
        self.load_data()

    # -------------------------
    # Add Book
    # -------------------------
    def add_book(self):
        book_id = input("Enter Book ID: ")

        if book_id in self.books:
            print("Book ID already exists.")
            return

        title = input("Enter Book Title: ")
        author = input("Enter Author Name: ")
        copies = int(input("Enter Number of Copies: "))

        self.books[book_id] = Book(book_id, title, author, copies)
        self.save_data()

        print("Book Added Successfully!")

    # -------------------------
    # Search by Title
    # -------------------------
    def search_title(self):
        title = input("Enter Book Title: ").lower()

        found = False

        for book in self.books.values():
            if title in book.title.lower():
                self.display_book(book)
                found = True

        if not found:
            print("No Book Found.")

    # -------------------------
    # Search by Author
    # -------------------------
    def search_author(self):
        author = input("Enter Author Name: ").lower()

        found = False

        for book in self.books.values():
            if author in book.author.lower():
                self.display_book(book)
                found = True

        if not found:
            print("No Book Found.")

    # -------------------------
    # Issue Book
    # -------------------------
    def issue_book(self):
        book_id = input("Enter Book ID: ")

        if book_id not in self.books:
            print("Book Not Found.")
            return

        book = self.books[book_id]

        available = book.copies - book.issued

        if available > 0:
            book.issued += 1
            self.save_data()
            print("Book Issued Successfully.")
        else:
            print("No Copies Available.")

    # -------------------------
    # Return Book
    # -------------------------
    def return_book(self):
        book_id = input("Enter Book ID: ")

        if book_id not in self.books:
            print("Book Not Found.")
            return

        book = self.books[book_id]

        if book.issued > 0:
            book.issued -= 1
            self.save_data()
            print("Book Returned Successfully.")
        else:
            print("No Issued Copies.")

    # -------------------------
    # Display Book Details
    # -------------------------
    def display_book(self, book):
        print("\n---------------------------")
        print("Book ID :", book.book_id)
        print("Title   :", book.title)
        print("Author  :", book.author)
        print("Copies  :", book.copies)
        print("Issued  :", book.issued)
        print("Available:", book.copies - book.issued)
        print("---------------------------")

    # -------------------------
    # Report
    # -------------------------
    def report(self):

        total_books = len(self.books)

        total_copies = 0
        issued_books = 0

        for book in self.books.values():
            total_copies += book.copies
            issued_books += book.issued

        print("\n========== Library Report ==========")
        print("Different Books :", total_books)
        print("Total Copies    :", total_copies)
        print("Issued Copies   :", issued_books)
        print("Available Copies:", total_copies - issued_books)
        print("====================================")

    # -------------------------
    # View All Books
    # -------------------------
    def view_books(self):

        if not self.books:
            print("Library is Empty.")
            return

        print("\n========== Book List ==========")

        for book in self.books.values():
            self.display_book(book)

    # -------------------------
    # Save JSON File
    # -------------------------
    def save_data(self):

        data = {}

        for book_id, book in self.books.items():
            data[book_id] = book.to_dict()

        with open(self.FILE_NAME, "w") as file:
            json.dump(data, file, indent=4)

    # -------------------------
    # Load JSON File
    # -------------------------
    def load_data(self):

        if not os.path.exists(self.FILE_NAME):
            return

        with open(self.FILE_NAME, "r") as file:
            data = json.load(file)

        for book_id, book_data in data.items():
            self.books[book_id] = Book.from_dict(book_data)


# -----------------------------
# Main Program
# -----------------------------
def main():

    library = Library()

    while True:

        print("\n========== Library Management ==========")
        print("1. Add Book")
        print("2. Search by Title")
        print("3. Search by Author")
        print("4. Issue Book")
        print("5. Return Book")
        print("6. View All Books")
        print("7. Library Report")
        print("8. Exit")

        choice = input("Enter Your Choice: ")

        if choice == "1":
            library.add_book()

        elif choice == "2":
            library.search_title()

        elif choice == "3":
            library.search_author()

        elif choice == "4":
            library.issue_book()

        elif choice == "5":
            library.return_book()

        elif choice == "6":
            library.view_books()

        elif choice == "7":
            library.report()

        elif choice == "8":
            print("Saving Data...")
            library.save_data()
            print("Thank You!")
            break

        else:
            print("Invalid Choice.")


if __name__ == "__main__":
    main()