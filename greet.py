def greet(name: str) -> str:
    return f"Hello, {name}!"


def farewell(name: str) -> str:
    """Return a goodbye message for name.

    >>> farewell("Ada")
    'Goodbye, Ada!'
    """
    return f"Goodbye, {name}!"


def welcome(name: str) -> str:
    """Return a welcome message for name.

    >>> welcome("Ada")
    'Welcome, Ada!'
    """
    return f"Welcome, {name}!"
