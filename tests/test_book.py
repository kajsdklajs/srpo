import pytest
from src.models import Book


def test_book_initializes_all_fields():
    book = Book(1, "Мастер и Маргарита", "М. А. Булгаков", 1967, 500)
    assert (
        book.id,
        book.name,
        book.author,
        book.year,
        book.price,
    ) == (1, "Мастер и Маргарита", "М. А. Булгаков", 1967, 500)


def test_book_string_representation():
    book = Book(1, "Книга", "Автор", 2020, 100)
    assert str(book) == "id - 1\nname - Книга\nauthor - Автор\nyear - 2020\nprice - 100"


@pytest.mark.parametrize("price", [0, 10.5, 999])
def test_book_accepts_price_values(price):
    assert Book(1, "Книга", "Автор", 2020, price).price == price
