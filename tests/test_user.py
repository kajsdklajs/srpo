from src.models import User


def test_user_initializes_name():
    assert User("Иван").name == "Иван"


def test_user_string_representation():
    assert str(User("Анна")) == "Имя пользователя - Анна"
