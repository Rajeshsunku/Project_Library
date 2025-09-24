# College Library Book Issuing System with Full OOP Concepts

# Base Class
class Library:
    def _init_(self):
        self.books = {}
        self.issued_books = {}

    # Encapsulation: book details are managed inside the class
    def add_book(self, book_id, title, author):
        if book_id in self.books:
            print("Book ID already exists!")
        else:
            self.books[book_id] = {"title": title, "author": author, "available": True}
            print(f"Book '{title}' added successfully.")

    def view_books(self):
        if not self.books:
            print("No books in the library yet.")
        else:
            print("\n--- Available Books ---")
            for book_id, info in self.books.items():
                status = "Available" if info["available"] else "Issued"
                print(f"ID: {book_id} | {info['title']} by {info['author']} | {status}")

    def issue_book(self, book_id, student_name):
        if book_id not in self.books:
            print("Invalid Book ID!")
            return
        if not self.books[book_id]["available"]:
            print("Sorry, this book is already issued.")
            return
        
        self.books[book_id]["available"] = False
        self.issued_books.setdefault(student_name, []).append(book_id)
        print(f"Book '{self.books[book_id]['title']}' issued to {student_name}.")

    def return_book(self, book_id, student_name):
        if student_name not in self.issued_books or book_id not in self.issued_books[student_name]:
            print("This student has not issued this book.")
            return
        
        self.issued_books[student_name].remove(book_id)
        if not self.issued_books[student_name]:
            del self.issued_books[student_name]
        self.books[book_id]["available"] = True
        print(f"Book '{self.books[book_id]['title']}' returned by {student_name}.")

    def view_issued_books(self):
        if not self.issued_books:
            print("No books are currently issued.")
        else:
            print("\n--- Issued Books ---")
            for student, book_ids in self.issued_books.items():
                titles = [self.books[b]["title"] for b in book_ids]
                print(f"{student}: {', '.join(titles)}")


# Derived Class (Inheritance)
class DigitalLibrary(Library):
    def _init_(self):
        super()._init_()
        self.ebooks = {}

    # Polymorphism: Overriding method
    def add_book(self, book_id, title, author, digital=False):
        if digital:
            self.ebooks[book_id] = {"title": title, "author": author}
            print(f"E-Book '{title}' added successfully (Digital Library).")
        else:
            # Call parent class method
            super().add_book(book_id, title, author)

    # New method only in DigitalLibrary
    def view_ebooks(self):
        if not self.ebooks:
            print("No e-books in the digital library.")
        else:
            print("\n--- E-Books ---")
            for book_id, info in self.ebooks.items():
                print(f"ID: {book_id} | {info['title']} by {info['author']}")


# Main Menu
def main():
    library = DigitalLibrary()   # using subclass instead of base class
    while True:
        print("\n==== College Library Menu ====")
        print("1. Add Book")
        print("2. View All Books")
        print("3. Issue Book")
        print("4. Return Book")
        print("5. View Issued Books")
        print("6. Add E-Book (Digital)")
        print("7. View E-Books")
        print("8. Exit")

        choice = input("Enter your choice (1-8): ")

        if choice == "1":
            book_id = input("Enter Book ID: ")
            title = input("Enter Book Title: ")
            author = input("Enter Book Author: ")
            library.add_book(book_id, title, author)

        elif choice == "2":
            library.view_books()

        elif choice == "3":
            book_id = input("Enter Book ID to issue: ")
            student_name = input("Enter Student Name: ")
            library.issue_book(book_id, student_name)

        elif choice == "4":
            book_id = input("Enter Book ID to return: ")
            student_name = input("Enter Student Name: ")
            library.return_book(book_id, student_name)

        elif choice == "5":
            library.view_issued_books()

        elif choice == "6":
            book_id = input("Enter E-Book ID: ")
            title = input("Enter E-Book Title: ")
            author = input("Enter E-Book Author: ")
            library.add_book(book_id, title, author, digital=True)

        elif choice == "7":
            library.view_ebooks()

        elif choice == "8":
            print("Exiting Library System. Goodbye!")
            break

        else:
            print("Invalid choice. Try again.")


if __name__ == "_main_":
    main()