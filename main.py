from library import add_book, view_books

while True:

    print("\n===== Library Management System =====")
    print("1. Add Book")
    print("2. View Books")
    print("3. Exit")

    choice = input("Enter your choice: ")

    if choice == "1":

        title = input("Enter Book Title: ")
        author = input("Enter Author Name: ")

        add_book(title, author)

        print("\nBook Added Successfully!")

    elif choice == "2":

        view_books()

    elif choice == "3":

        print("\nThank You!")
        break

    else:

        print("\nInvalid Choice!")