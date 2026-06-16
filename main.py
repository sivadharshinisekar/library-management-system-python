books = []

def add_book():
    book_id = input("Enter Book ID: ")
    title = input("Enter Book Title: ")
    author = input("Enter Author Name: ")

    book = {
        "book_id": book_id,
        "title": title,
        "author": author,
        "issued": False
    }

    books.append(book)
    print("Book Added Successfully!")

def view_books():
    if not books:
        print("No books available")
        return

    for book in books:
        print("\n------------------")
        print("Book ID:", book["book_id"])
        print("Title:", book["title"])
        print("Author:", book["author"])
        print("Issued:", book["issued"])

def search_book():
    book_id = input("Enter Book ID: ")

    for book in books:
        if book["book_id"] == book_id:
            print(book)
            return

    print("Book Not Found")

def issue_book():
    book_id = input("Enter Book ID to Issue: ")

    for book in books:
        if book["book_id"] == book_id:
            if not book["issued"]:
                book["issued"] = True
                print("Book Issued Successfully")
            else:
                print("Book Already Issued")
            return

    print("Book Not Found")

def return_book():
    book_id = input("Enter Book ID to Return: ")

    for book in books:
        if book["book_id"] == book_id:
            if book["issued"]:
                book["issued"] = False
                print("Book Returned Successfully")
            else:
                print("Book Was Not Issued")
            return

    print("Book Not Found")

while True:
    print("\n===== Library Management System =====")
    print("1. Add Book")
    print("2. View Books")
    print("3. Search Book")
    print("4. Issue Book")
    print("5. Return Book")
    print("6. Exit")

    choice = input("Enter Choice: ")

    if choice == "1":
        add_book()

    elif choice == "2":
        view_books()

    elif choice == "3":
        search_book()

    elif choice == "4":
        issue_book()

    elif choice == "5":
        return_book()

    elif choice == "6":
        print("Thank You")
        break

    else:
        print("Invalid Choice")