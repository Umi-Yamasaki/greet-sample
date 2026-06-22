from greet import greet, add


def test_greet():
    assert greet("World") == "Hello, World!"


def test_greet_empty_name():
    assert greet("") == "Hello, !"


def test_add():
    assert add(2, 3) == 5


def test_add_negative():
    assert add(-1, 1) == 0


def test_greet_returns_string():
    assert isinstance(greet("Alice"), str)
