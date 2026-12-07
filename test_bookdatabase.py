import unittest
from unittest.mock import Mock
import bookdatabase as db


class TestBookDatabase(unittest.TestCase):

    def test_lookupbook(self):
        mock_conn = Mock()
        mock_cursor = Mock()
        mock_conn.cursor.return_value = mock_cursor

        mock_cursor.fetchall.return_value = [("The Hunger Games", "Suzanne", "Collins", "Dystopian")]
        result = db.lookupbook(mock_conn, "The Hunger Games")

        self.assertEqual(result, [("The Hunger Games", "Suzanne", "Collins", "Dystopian")])

    def test_bookreturn(self):
        mock_conn = Mock()
        mock_cursor = Mock()
        mock_conn.cursor.return_value = mock_cursor

        mock_cursor.fetchall.return_value = [("The Hunger Games", "Suzanne", "Collins", "Dystopian"), ("IT", "Stephen", "King", "Horror")]
        result = db.bookdisplay(mock_conn)

        self.assertEqual(result, [("The Hunger Games", "Suzanne", "Collins", "Dystopian"), ("IT", "Stephen", "King", "Horror")])