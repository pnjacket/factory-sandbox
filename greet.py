import os


def greet(name: str) -> str:
    """Return a greeting for name.

    >>> greet("Ada")
    'Hi there, Ada!!'
    """
    return f"Hi there, {name}!!"


def farewell(name: str) -> str:
    """Return a goodbye message for name.

    >>> farewell("Ada")
    'Goodbye, Ada!'
    """
    return f"Goodbye, {name}!"


def cheers(name: str) -> str:
    """Return a cheers message for name.

    >>> cheers("Ada")
    'Cheers, Ada!'
    """
    return f"Cheers, {name}!"


def good_night(name: str) -> str:
    """Return a good-night message for name.

    >>> good_night("Ada")
    'Good night, Ada!'
    """
    return f"Good night, {name}!"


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


def congratulate(name: str) -> str:
    """Return a congratulations message for name.

    >>> congratulate("Ada")
    'Congratulations, Ada!'
    """
    return f"Congratulations, {name}!"


def good_luck(name: str) -> str:
    """Return a good-luck message for name.

    >>> good_luck("Ada")
    'Good luck, Ada!'
    """
    return f"Good luck, {name}!"


def get_well(name: str) -> str:
    """Return a get-well message for name.

    >>> get_well("Ada")
    'Get well soon, Ada!'
    """
    return f"Get well soon, {name}!"


def happy_new_year(name: str) -> str:
    """Return a happy-new-year message for name.

    >>> happy_new_year("Ada")
    'Happy new year, Ada!'
    """
    return f"Happy new year, {name}!"


def where() -> str:
    """Return "ci" when the CI environment variable is set and not empty, else "local"."""
    return "ci" if os.environ.get("CI") else "local"
