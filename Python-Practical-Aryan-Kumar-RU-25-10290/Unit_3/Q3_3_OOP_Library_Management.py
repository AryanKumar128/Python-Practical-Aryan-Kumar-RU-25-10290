# Name: Aryan Kumar
# Roll Number: RU-25-10290
# Unit: 3
# Question Number: 3.3
# OOP Library Management Capstone

from datetime import date, timedelta

class Book:
    def __init__(self, isbn, title, author):
        if not self.validate_isbn(isbn):
            raise ValueError("ISBN must contain 10 or 13 digits.")
        self.isbn, self.title, self.author = isbn, title, author
        self.available = True

    @staticmethod
    def validate_isbn(isbn):
        return isbn.isdigit() and len(isbn) in (10, 13)

class Member:
    def __init__(self, member_id, name):
        self.member_id, self.name = member_id, name
        self.borrowed_books = []
        self.fine_balance = 0.0

class Library:
    default_loan_days = 14

    def __init__(self):
        self.catalog = {}
        self.transactions = []

    @classmethod
    def set_default_loan_days(cls, days):
        if days <= 0: raise ValueError("Loan days must be positive.")
        cls.default_loan_days = days

    def add_book(self, book):
        if book.isbn in self.catalog:
            raise ValueError("A book with this ISBN already exists.")
        self.catalog[book.isbn] = book

    def search(self, query):
        query = query.lower()
        return [book for book in self.catalog.values()
                if query in book.title.lower() or query in book.author.lower()]

    def issue(self, member, isbn):
        book = self.catalog.get(isbn)
        if book is None: raise ValueError("Book not found.")
        if not book.available: raise ValueError("Book is currently unavailable.")
        if len(member.borrowed_books) >= 3: raise ValueError("Borrowing limit reached (3 books).")
        due = date.today() + timedelta(days=self.default_loan_days)
        book.available = False
        member.borrowed_books.append((isbn, due))
        self.transactions.append(f"{date.today()}: {member.name} borrowed {book.title}")
        print("Issued successfully. Due date:", due)

    def return_book(self, member, isbn, return_date=None):
        record = next((item for item in member.borrowed_books if item[0] == isbn), None)
        if record is None: raise ValueError("This member has not borrowed that book.")
        return_date = return_date or date.today()
        days_late = max(0, (return_date - record[1]).days)
        fine = days_late * 5.0
        member.fine_balance += fine
        member.borrowed_books.remove(record)
        self.catalog[isbn].available = True
        self.transactions.append(f"{return_date}: {member.name} returned {self.catalog[isbn].title}; fine ₹{fine:.2f}")
        print(f"Book returned. Late fine: ₹{fine:.2f}")

def main():
    library = Library()
    member = Member("M101", "Aryan")
    library.add_book(Book("9780135166307", "Python Crash Course", "Eric Matthes"))
    library.add_book(Book("9781492051367", "Learning Python", "Mark Lutz"))
    while True:
        print("\n1. Search books  2. Issue book  3. Return book  4. Member status  0. Exit")
        choice = input("Choose: ").strip()
        try:
            if choice == "1":
                query = input("Title/author: ")
                matches = library.search(query)
                for book in matches:
                    print(book.isbn, book.title, "-", book.author,
                          "| Available" if book.available else "| Issued")
                if not matches: print("No matching books.")
            elif choice == "2":
                library.issue(member, input("ISBN: ").strip())
            elif choice == "3":
                library.return_book(member, input("ISBN: ").strip())
            elif choice == "4":
                print("Member:", member.name, "| Borrowed:", member.borrowed_books,
                      "| Fine balance: ₹", member.fine_balance)
            elif choice == "0":
                break
            else:
                print("Invalid choice.")
        except ValueError as error:
            print("Library error:", error)
    print("\nTransaction log:")
    for transaction in library.transactions:
        print("-", transaction)

if __name__ == "__main__":
    main()
