from src.models import Book, Library
from src.services.report_service import create_library_report


def test_report_contains_book_data():
    report = create_library_report(Library([Book(1, "Книга", "Автор", 2024, 125.5)]))
    assert "Количество книг: 1" in report
    assert "Общая стоимость: 125.50" in report
    assert "Книга — Автор (2024), 125.50" in report


def test_report_for_empty_library():
    report = create_library_report(Library())
    assert "Количество книг: 0" in report
    assert "Библиотека пуста" in report
