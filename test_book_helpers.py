import unittest

import book_helpers


class TestBookHelpers(unittest.TestCase):
    #test star inputs
    def test_correct_rating(self):
        input = 1
        validation = book_helpers.validate_rating(input)
        self.assertEqual(validation, input)

    def test_zero_rating(self):
        input = 0
        validation = book_helpers.validate_rating(input)
        self.assertFalse(validation)

    def test_negative_rating(self):
        input = -3
        validation = book_helpers.validate_rating(input)
        self.assertFalse(validation)

    def test_large_rating(self):
        input = 10
        validation = book_helpers.validate_rating(input)
        self.assertFalse(validation)

    def test_letter_rating(self):
        input = "A"
        validation = book_helpers.validate_rating(input)
        self.assertFalse(validation)

    #test date input

    def test_date_correct(self):
        input = "2026-10-12"
        validation = book_helpers.validate_date(input)
        self.assertFalse(validation)

    def test_date_incorrect_format(self):
        input = "10-2-2026"
        validation = book_helpers.validate_date(input)
        self.assertFalse(validation)\

    def test_date_incorrect(self):
        input = "2026-14-37"
        validation = book_helpers.validate_date(input)
        self.assertFalse(validation)

    #test book inputs

    def test_book_missing_title(self):
        input = ""
        author_first = "Temp"
        author_last = "Temp"
        genre= "Horror"
        validation = book_helpers.validate_book(input, author_first, author_last, genre)
        self.assertFalse(validation)

    def test_book_missing_authrofirst(self):
        input = "Temp"
        author_first = ""
        author_last = "Temp"
        genre= "Horror"
        validation = book_helpers.validate_book(input, author_first, author_last, genre)
        self.assertFalse(validation)

    def test_book_missing_authrolast(self):
        input = "Temp"
        author_first = "Temp"
        author_last = ""
        genre= "Horror"
        validation = book_helpers.validate_book(input, author_first, author_last, genre)
        self.assertFalse(validation)

    def test_book_missing_genre(self):
        input = "Temp"
        author_first = "Temp"
        author_last = "Temp"
        genre= ""
        validation = book_helpers.validate_book(input, author_first, author_last, genre)
        self.assertFalse(validation)

    def test_book_correct(self):
        input = "Hunger Games"
        author_first = "Suzanne"
        author_last = "Collins"
        genre = "Dystopian"
        validation = book_helpers.validate_book(input, author_first, author_last, genre)
        self.assertTrue(validation)

    def test_author_format_correct(self):
        author_first = "Temp"
        author_last = "Temp"
        self.assertEqual(book_helpers.format_author(author_first, author_last), "Temp Temp")