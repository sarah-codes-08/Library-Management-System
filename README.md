#Library Management System

A menu-driven Library Management System developed using Python. This program allows users to manage library book records through a simple command-line interface.

#Features

The program provides the following operations:

- Add Books: Add new book records using a unique Book ID, title, author, category, price and availability status.
- Display Books: View all the book records stored in the system.
- Search Books: Retrieve book details using the Book ID.
- Update Records: Modify existing book details, including title, author, price, category and availability.
- Delete Records: Remove a book record using its Book ID.
- Issue Books: Change the availability status of a book from available to issued.
- Return Books: Update the status of an issued book to available.

#Technologies Used

- Programming Language: Python
- Concepts Used:
  - Dictionaries
  - Functions
  - Conditional Statements
  - Loops
  - Match-Case Statements
  - User Input and Output

#How to Run

1. Download or clone this repository.
2. Make sure Python 3.10 or later is installed.
3. Open the project folder in your preferred Python editor.
4. Run `Dictionary_LMS.py`.
5. Follow the menu displayed in the terminal and enter your choice of operation.

# Sample Output

Main Menu


=============LIBRARY MANAGEMENT SYSTEM================

1.ADD BOOKS TO RECORD
2.DISPLAY ALL BOOK RECORDS
3.SEARCH BOOK
4.UPDATE BOOK RECORD
5.DELETE BOOK RECORD
6.ISSUE BOOK
7.RETURN BOOK
8.EXIT

Enter the choice of operation:1
(Adding a book:)
Enter Book ID: 101
Enter book title: The Alchemist
Enter author name: Paulo Coelho
Enter book category: Fiction
Enter price: 250
Enter book status(available or issued): available

Book record added successfully.


(Searching for a Book:)


Enter Book ID to search: 101

=====DETAILS OF BOOK SEARCHED=====
Book id: 101
Book title: The Alchemist
Author name: Paulo Coelho
Book category: Fiction
Book price: 250.0
Book availability: available
....
The while loop runs repeating the menu and selected choices until 8 is chosen where it breaks and the program terminates.
#Note

- Book records are stored using a Python dictionary. More specifically it uses a nested dictionary.
  "books" is a dictionary that stores book IDs as keys and their details as elements, where the elements in turn are separate dictionaries corresponding to their book ids.
- Data is maintained during the execution of the program but is not permanently saved. Records are lost when the program terminates.
- Availability status must be entered as `available` or `issued` in lowercase.

#Author

**Sarah Laiba**

A student exploring programming and software development through practical projects. 
