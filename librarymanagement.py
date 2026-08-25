
'''
library management system
--------------------------
'''

books = {}

while True:
    print("\n===== LIBRARY MANAGEMENT SYSTEM =====")
    print("1. Add Book")
    print("2. View Books")
    print("3. Search Book")
    print("4. Delete Book")
    print("5. Exit")

    choice = input("Enter your choice: ")

    # Add Book
    if choice == "1":
        book_id = input("Enter Book ID: ")
        title = input("Enter Book Title: ")
        author = input("Enter Author Name: ")

        books[book_id] = {
            "title": title,
            "author": author,
            "status": "Available"
        }

        print("Book added successfully!")

    # View Books
    elif choice == "2":
        if len(books) == 0:
            print("No books found.")
        else:
            print("\n----- BOOK DETAILS -----")
            for book_id, details in books.items():
                print("Book ID:", book_id)
                print("Title:", details["title"])
                print("Author:", details["author"])
                print("Status:", details["status"])
                print("------------------------")

    # Search Book
    elif choice == "3":
        book_id = input("Enter Book ID to search: ")

        if book_id in books:
            print("Book Found!")
            print("Title:", books[book_id]["title"])
            print("Author:", books[book_id]["author"])
            print("Status:", books[book_id]["status"])
        else:
            print("Book not found.")

    # Delete Book
    elif choice == "4":
        book_id = input("Enter Book ID to delete: ")

        if book_id in books:
            del books[book_id]
            print("Book deleted successfully!")
        else:
            print("Book not found.")

    # Exit
    elif choice == "5":
        print("Thank you for using Library Management System!")
        break

    else:
        print("Invalid choice!")
