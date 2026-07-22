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