class Book:
    def __init__(self, id, name, author, year, price):
        self.id = id
        self.name = name
        self.author = author
        self.year = year
        self.price = price

    def __str__(self):
        return (
            f"id - {self.id}\n"
            f"name - {self.name}\n"
            f"author - {self.author}\n"
            f"year - {self.year}\n"
            f"price - {self.price}"
        )
