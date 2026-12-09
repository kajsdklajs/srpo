import pytest
from src.models import Book, Library


@pytest.fixture
def library():
    return Library(
        [
            Book(1, "Мастер и Маргарита", "М. Булгаков", 1967, 500),
            Book(2, "Преступление и наказание", "Ф. Достоевский", 1866, 450),
            Book(3, "Собачье сердце", "М. Булгаков", 1925, 300),
        ]
    )


def test_library_adds_book(library):
    book = Book(4, "Идиот", "Ф. Достоевский", 1869, 400)
    assert library.add_book(book) is book
    assert library.get_book(4) is book
    assert len(library) == 4


def test_library_rejects_duplicate_id(library):
    with pytest.raises(ValueError):
        library.add_book(Book(1, "Другая книга", "Автор", 2000, 100))


def test_library_rejects_non_book():
    with pytest.raises(TypeError):
        Library().add_book("не книга")


def test_library_get_missing_book(library):
    assert library.get_book(999) is None


def test_library_removes_book(library):
    assert library.remove_book(2) is True
    assert library.get_book(2) is None
    assert len(library) == 2


def test_library_remove_missing_book(library):
    assert library.remove_book(999) is False


def test_library_search_by_name(library):
    assert [b.id for b in library.search_by_name("мастер")] == [1]


def test_library_search_by_author_case_insensitive(library):
    assert [b.id for b in library.search_by_author("БУЛГАКОВ")] == [1, 3]


def test_library_iterates_books(library):
    assert [b.id for b in library] == [1, 2, 3]


def test_empty_library():
    assert len(Library()) == 0
