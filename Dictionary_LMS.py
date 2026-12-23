
books={}
def add_books():
    bookid=input("Enter Book ID:")
    if  bookid not in books:
        title=input("Enter book title:")
        author=input("Enter author name:")
        category=input("Enter book category:")
        price=float(input("Enter price:"))
        availability=input("Enter book status(available or issued):")
        if availability=="available" or availability=="issued":
            books[bookid]={"title":title,"author":author,"category":category,"price":price,"availability":availability}
            print("Book record added successfully.")
        else:
            print("Invalid entry.Try again.")
    else:
        print("Book records already exists!")

def display_books():
    if not books:
        print("No records found.")
        return
    for bookid,book in books.items():
        print("====LIBRARY BOOK RECORDS====")
        print("Book id:",bookid)
        print("Book title:",book["title"])
        print("Author name:",book["author"])
        print("Book category:",book["category"])
        print("Book price:",book["price"])
        print("Book availability:",book["availability"])
        print("-----------------------------")
def update_books():
    print("Choose what needs to be updated:")
    print("1.Book Title")
    print("2.Author")
    print("3.Price")
    print("4.Category")
    print("5.Availability")
    choice=int(input("Enter your choice(1-5):"))
    bookid=input("Enter Book ID to update:")
    if bookid in books:
        book=books[bookid]
        update=True
        match choice:
            case 1:
                title=input("Enter new book title:")
                books[bookid]["title"]=title
                print("Records updated successfully.")

            case 2:
                author=input("Enter new author name:")
                books[bookid]["author"]=author
                print("Records updated successfully.")

            case 3:
                price=float(input("Enter new price:"))
                books[bookid]["price"]=price
                print("Records updated successfully.")

            case 4:
                category=input("Enter new book category:")
                books[bookid]["category"]=category
                print("Records updated successfully.")

            case 5:
                availability=input("Enter new book availability status:")
                if availability=="issued" or availability=="available":
                    books[bookid]["availability"]=availability
                    print("Records updated successfully.")
                else:
                    update=False
                    print("Invalid entry")
                    
            case _:
                print("Invalid choice.Try again")
                update=False
                return
        if update:
            print("====UPDATED BOOK RECORD====")
            print("Book id:",bookid)
            print("Book title",book["title"])
            print("Author name:",book["author"])
            print("Book category:",book["category"])
            print("Book price:",book["price"])
            print("Book availability:",book["availability"])
            print("-----------------------------")
    else:
        print("Book records not found.")
def search_books():
    bookid=input("Enter Book ID to search:")
    if bookid in books:
        book=books[bookid]
        print("=====DETAILS OF BOOK SEARCHED=====")
        print("Book id:",bookid)
        print("Book title",book["title"])
        print("Author name:",book["author"])
        print("Book category:",book["category"])
        print("Book price:",book["price"])
        print("Book availability:",book["availability"])
        print("-----------------------------")

    else:
        print("Book records not found.")
def issue_books():
    bookid=input("Enter Book ID to issue:")
    if bookid in books:
        book=books[bookid]
        if book["availability"]=="issued":
            print("Book already issued,comeback later.")
        else:
            books[bookid]["availability"]="issued"
            print("Book id:",bookid)
            print("Book title",book["title"])
            print("Author name:",book["author"])
            print("Book category:",book["category"])
            print("Book price:",book["price"])
            print("Book availability:",book["availability"])
            print("-----------------------------")
    else:
        print("Book records not found.")
def return_books():
    bookid=input("Enter Book ID to return:")
    if bookid in books:
        book=books[bookid]
        if book["availability"]=="issued":
            books[bookid]["availability"]="available"
            print("Book id:",bookid)
            print("Book title",book["title"])
            print("Author name:",book["author"])
            print("Book category:",book["category"])
            print("Book price:",book["price"])
            print("Book availability:",book["availability"])
            print("-----------------------------")
        else:
            print("Invalid. Book is already available.")
    
    else:
        print("Book records not found.")
def delete_books():
    bookid=input("Enter Book ID to delete:")
    if bookid in books:
        
        del books[bookid]
        print("Book record deleted succesfully")
    else:
        print("No record found")

while True:
    print("=============LIBRARY MANAGEMENT SYSTEM================")
    print("1.ADD BOOKS TO RECORD")
    print("2.DISPLAY ALL BOOK RECORDS")
    print("3.SEARCH BOOK")
    print("4.UPDATE BOOK RECORD")
    print("5.DELETE BOOK RECORD")
    print("6.ISSUE BOOK")
    print("7.RETURN BOOK")
    print("8.EXIT")
    option=int(input("Enter the choice of operation(1-7) to perform:"))
    if option==1:
        add_books()
    elif option==2:
        display_books()
    elif option==3:
        search_books()
    elif option==4:
        update_books()
    elif option==5:
        delete_books()
    elif option==6:
        issue_books()
    elif option==7:
        return_books()
    elif option==8:
        print("Exiting program....")
        break
    else:
        print("Invaalid choice.Try again")
        
    
        
        
        
            
