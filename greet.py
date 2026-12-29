import os


def greet(name: str) -> str:
    """Return a greeting for name, ending with two exclamation marks.

    >>> greet("Ada")
    'Hello, Ada!!'
    """
    return f"Hello, {name}!!"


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


def where() -> str:
    """Return "ci" when the CI environment variable is set and not empty, else "local"."""
    return "ci" if os.environ.get("CI") else "local"
