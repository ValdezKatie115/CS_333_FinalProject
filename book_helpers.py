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
        return True
    except (ValueError, TypeError):
        return False

def validate_book(title, author_first, author_last, genre):
    if not title.strip():
        return False
    if not author_first.strip():
        return False
    if not author_last.strip():
        return False
    if not genre.strip():
        return False
    return True

def format_author(first, last):
    return f"{first.strip()} {last.strip()}"