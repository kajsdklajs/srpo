from .book import Book


class Library:
    """Управляет коллекцией книг библиотеки."""

    def __init__(self, books=None):
        self.books = []
        for book in books or []:
            self.add_book(book)

    def add_book(self, book):
        if not isinstance(book, Book):
            raise TypeError("В библиотеку можно добавлять только объекты Book")
        if self.get_book(book.id) is not None:
            raise ValueError(f"Книга с id={book.id} уже существует")
        self.books.append(book)
        return book

    def get_book(self, book_id):
        return next((book for book in self.books if book.id == book_id), None)

    def remove_book(self, book_id):
        book = self.get_book(book_id)
        if book is None:
            return False
        self.books.remove(book)
        return True

    def search_by_name(self, name):
        query = name.casefold()
        return [book for book in self.books if query in book.name.casefold()]

    def search_by_author(self, author):
        query = author.casefold()
        return [book for book in self.books if query in book.author.casefold()]

    def __len__(self):
        return len(self.books)

    def __iter__(self):
        return iter(self.books)
