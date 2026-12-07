import tkinter as tk
import unittest
from unittest.mock import patch, MagicMock
from gui import LibraryApp

class TestLibraryApp(unittest.TestCase):
    def setUp(self):
        self.conn = MagicMock()
        self.app = LibraryApp(self.conn)
        self.app.withdraw()

    def tearDown(self):
        self.app.destroy()

    @patch("gui.db")
    @patch("gui.helpers")
    def test_clear_fields(self, mock_helpers, mock_db):
        mock_helpers.validate_book.return_value = True
        mock_db.get.return_value = 1
        self.app.bookTitle.insert(0, "Hunger Games")
        self.app.val_authorFirst.insert(0, "Suzanne")

        self.app.add_your_books()

        mock_db.addBook.assert_called_once()
        self.assertEqual(self.app.bookTitle.get(), "")

    @patch("gui.db")
    def test_book_lookup_displays_results(self, mock_db):
        mock_db.lookupbook.return_value = [("Hunger Games", "Suzanne", "Collins", "Dystopian")]
        self.app.bookEntry.insert(0, "Hunger Games")

        self.app.book_lookUp()

        text = self.app.bookText.get("1.0", tk.END)
        self.assertIn("Hunger Games", text)
        self.assertIn("Suzanne Collins", text)

    @patch("gui.db")
    def test_genre_lookup_results(self, mock_db):
        mock_db.genrechoise.return_value = [("Hunger Games",)]
        self.app.bookEntry.insert(0, "Dystopian")

        self.app.genre_lookUp()

        text = self.app.genreText.get("1.0", tk.END)
        self.assertIn("Hunger Games", text)
