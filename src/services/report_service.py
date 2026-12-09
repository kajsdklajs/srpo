def create_library_report(library):
    """Формирует текстовый отчет о составе библиотеки."""
    books = list(library)
    total_value = sum(book.price for book in books)
    lines = [
        "ОТЧЕТ О БИБЛИОТЕКЕ",
        f"Количество книг: {len(books)}",
        f"Общая стоимость: {total_value:.2f}",
        "",
        "Список книг:",
    ]
    if not books:
        lines.append("Библиотека пуста")
    else:
        for book in books:
            lines.append(
                f"{book.id}. {book.name} — {book.author} "
                f"({book.year}), {book.price:.2f}"
            )
    return "\n".join(lines)
