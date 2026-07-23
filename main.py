from library import add_book, view_books, search_book, delete_book, update_book

while True:

    print("\n===== Library Management System =====")
    print("1. Add Book")
    print("2. View Books")
    print("3. Search Book")
    print("4. Delete Book")
    print("5. Update Book")
    print("6. Exit")

    choice = input("Enter your choice: ")

    if choice == "1":

        title = input("Enter Book Title: ")
        author = input("Enter Author Name: ")

        add_book(title, author)

        print("\nBook Added Successfully!")

    elif choice == "2":

        view_books()

    elif choice == "3":

        title = input("Enter Book Title: ")

        search_book(title)

    elif choice == "4":

        title = input("Enter Book Title to Delete: ")

        delete_book(title)

    elif choice == "5":

        old_title = input("Enter Existing Book Title: ")
        new_title = input("Enter New Book Title: ")
        new_author = input("Enter New Author Name: ")

        update_book(old_title, new_title, new_author)

    elif choice == "6":

        print("\nThank You!")
        break

    else:

        print("\nInvalid Choice!")