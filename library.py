books = []


def add_book(title, author):
    book = {
        "title": title,
        "author": author
    }
    books.append(book)


def view_books():
    if not books:
        print("\nNo books available.")
        return

    print("\n===== Books List =====")

    for index, book in enumerate(books, start=1):
        print(f"{index}. {book['title']} - {book['author']}")


def search_book(title):
    for book in books:
        if book["title"].lower() == title.lower():
            print("\nBook Found")
            print(f"Title : {book['title']}")
            print(f"Author : {book['author']}")
            return

    print("\nBook Not Found.")


def delete_book(title):
    for book in books:
        if book["title"].lower() == title.lower():
            books.remove(book)
            print("\nBook Deleted Successfully!")
            return

    print("\nBook Not Found.")


def update_book(old_title, new_title, new_author):
    for book in books:
        if book["title"].lower() == old_title.lower():
            book["title"] = new_title
            book["author"] = new_author
            print("\nBook Updated Successfully!")
            return

    print("\nBook Not Found.")