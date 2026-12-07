from datetime import datetime

def validate_rating(stars):
    try:
        stars = int(stars)
    except (ValueError, TypeError):
        return False

    return 1 <= stars <= 5

def validate_date(date):
    try:
        datetime.strptime(date, "%Y-%m-%d")
    except (ValueError, TypeError):
        return False

def validate_book(title, author_first, author_last, genre):
    return all(
        value.strip()
        for value in (title, author_first, author_last, genre)
        if isinstance(value, str)
        ) and all (
        isinstance(value, str)
        for value in (title, author_first, author_last, genre)
    )

def format_author(first, last):
    return f"{first.strip()} {last.strip()}"