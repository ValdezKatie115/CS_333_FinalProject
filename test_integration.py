import os
import unittest

import bookdatabase as db
from gui import LibraryApp
import getpass

class TestIntegration(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        password = os.environ.get("DB_PASSWORD") or getpass.getpass('Password: ')
        cls.conn = db.get_connection(password)
    @classmethod
    def tearDownClass(cls):
        cls.conn.close()

    def test_same_genre_same_id(self):
        id1 = db.addGenre(self.conn, "Fantasy")
        id2 = db.addGenre(self.conn, "Fantasy")
        self.assertEqual(id1, id2)

    def test_same_author_same_id(self):
        id1 = db.addAuthor(self.conn, "AuthorFirst", "AuthorLast")
        id2 = db.addAuthor(self.conn, "AuthorFirst", "AuthorLast")
        self.assertEqual(id1, id2)

    #First integration test adds a new book to the book database and then looks up the book
    #This ensures that the database is adding in a new book and can retrieve it.
    def test_addbook_lookup(self):
        Title = "New Title"
        Author_First = "First"
        Author_last = "Last"
        Genre = "Genre"
        book_type = "Hardcover"
        read_status = "1"
        summary = "Random summary"

        bookID = db.addBook(self.conn, Title, Author_First, Author_last, Genre, book_type, read_status, summary)

        result = db.lookupbook(self.conn, "New Title")

        self.assertEqual(result, [(Title, Author_First, Author_last, summary)])
        db.deleteBook(self.conn, bookID)

    #similar to the lookup this integration tests the adding book funciotn and then the genre lookup
    #this tests the integration between the database funciton and the funcitonality of the database
    def test_sort_genre(self):
        Title = "New Title"
        Author_First = "First"
        Author_last = "Last"
        Genre = "Genre"
        book_type = "Hardcover"
        read_status = "1"
        summary = "Random summary"

        bookID = db.addBook(self.conn, Title, Author_First, Author_last, Genre, book_type, read_status, summary)

        result = db.genrechoise(self.conn,Genre)

        self.assertEqual(result, [(Title,)])
        db.deleteBook(self.conn, bookID)

    def test_add_display_book(self):
        Title = "Temp"
        Author_First = "First"
        Author_last = "Last"
        Genre = "Genre"
        book_type = "Hardcover"
        read_status = "1"
        summary = "Random summary"

        bookID = db.addBook(self.conn, Title, Author_First, Author_last, Genre, book_type, read_status, summary)

        row = db.bookdisplay(self.conn)

        self.assertIn(('Temp', 'First', 'Last', 'Genre', 'Random summary'), row)
        db.deleteBook(self.conn, bookID)


