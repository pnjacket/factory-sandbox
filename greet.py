import os


def greet(name: str) -> str:
    """Return a greeting for name.

    >>> greet("Ada")
    'Hello there, Ada!!'
    """
    return f"Hello there, {name}!!"


def farewell(name: str) -> str:
    """Return a goodbye message for name.

    >>> farewell("Ada")
    'Goodbye, Ada!'
    """
    return f"Goodbye, {name}!"


def thanks(name: str) -> str:
    """Return a thank-you message for name.

    >>> thanks("Ada")
    'Thank you, Ada!'
    """
    return f"Thank you, {name}!"


def welcome(name: str) -> str:
    """Return a welcome message for name.

    >>> welcome("Ada")
    'Welcome, Ada!'
    """
    return f"Welcome, {name}!"


def where() -> str:
    """Return "ci" when the CI environment variable is set and not empty, else "local"."""
    return "ci" if os.environ.get("CI") else "local"
