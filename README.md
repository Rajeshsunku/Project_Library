# About_project
📚 College Library (Book Issue System)

📖 Overview
Description: This a Python project that replicates College Library Management and is developed using Object-Oriented Programming(OOP) concepts.
It allows:
Adding new books
Viewing available books
Issuing books to students
Returning books
Viewing issued books
E-Books Management (via Digital Library extension)
The project is easy enough to be tackled by novices and encompasses all four fundamentals of OPP:
Encapsulation – The classes encapsulate books and information to be lent.
Abstraction – No direct user input channel. Users communicate through menu and noshitenced by menu may be received
knowing internal data structures.
Inheritance – DigitalLibrary is inheriting Library.
Polymorphism – Method add_book of course overridden so it can handle physical books and e-books.
🛠 Features
📗 Add new physical books
📘 See all books with availability
📕 Issue books and return to students.
📒 Keep records on which student has borrowed which book
💻 Edit digital books and organize them individually (E-Books)
🧾 Menu-driven interface
🏗 Project Structure
library_system. py # Main program file
README. md # Documentation file Here you can put info about the file's purpose etc. md = markdown --> ) pvcreate /dev/md0 ( This time, I only get a "File exists" If i try the same with /dev/md, it works as expected) mkfs.ext4 /dev/ABC vgcreate.
🚀 How to Run
Make sure you have Python 3. x installed.
Download or clone the project.
Run the following in a terminal in the project directory.
Run the program:
python library_system.py
Follow the on-screen menu:
College Library Menu ====
Add Book
View All Books
Issue Book
Return Book
View Issued Books
Add E-Book (Digital)
View E-Books
Exit
🧑‍💻 Example Usage
Add Book → Input Book ID, Title, Author.
Book Issue → Fill the Book Id and Name of Student.
Return Book →Student returns the borrowed book.
Add E-Book → Friar stores the book in a digital library.
View Issued Books → Display list of the books that are issued.
📂 OOP Concepts Demonstrated
Class & Object: Library and DigitalLibrary 64 concept (or modeling) from the OOP perspective.
Encapsulation: data which is kept and operated on by the class.
Abstraction: User is working at a menu level, not CRT or dictionaries
Inheritance: DigitalLibrary(Library)
Polymorphism: add_book() behaves differently in Library and DigitalLibrary
✅ Future Enhancements
Save data in a file (so the books will be there when users exit program)
Include due dates and calculate late fees
GUI version with Tkinter or PyQt.
Database integration (SQLite/MySQL)
📌 Author (Rajesh sunku)

Developed Project to demonstrate Python OOP concepts in a real-world system.
Made for development project at college - to show Python OOP concepts in a real world program.
