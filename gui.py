import tkinter as tk

import bookdatabase as db
import book_helpers as helpers

class LibraryApp(tk.Tk):
    def __init__(self, conn):
        super().__init__()

        self.geometry("500x700")
        self.title("Personal Online Library")

        self.conn = conn

        self.mainFrame = tk.Frame(self)
        self.addBookFrame = tk.Frame(self)
        self.allBooksFrame = tk.Frame(self)
        self.topbookFrame = tk.Frame(self)
        self.lookupbooksFrame = tk.Frame(self)
        self.genresFrame = tk.Frame(self)
        self.ratingsFrame = tk.Frame(self)

        self.create_frames()
        self.create_main_menu()
        self.create_add_books_screen()
        self.create_bookshelf_screen()
        self.create_lookup_screen()
        self.create_top_books_screen()
        self.create_genre_screen()
        self.create_rating_screen()

        self.raise_frame(self.mainFrame)

        self.clear_label()
        self.bad_input()

    def create_frames(self):
        for frame in (
                self.mainFrame,
                self.addBookFrame,
                self.topbookFrame,
                self.allBooksFrame,
                self.lookupbooksFrame,
                self.genresFrame,
                self.ratingsFrame):
            frame.grid(row=0, column=0, sticky="nsew")

    def raise_frame(self, frame):
        frame.tkraise()

    def create_main_menu(self):
        addBookFrameButton = tk.Button(self.mainFrame, text="Start Adding Books", width='15', height='4',
                                       command=lambda: self.raise_frame(self.addBookFrame))
        addBookFrameButton.pack(pady=5)
        allBooksFrameButton = tk.Button(self.mainFrame, text="Go to your bookshelf", width='15', height='4',
                                        command=lambda: self.raise_frame(self.allBooksFrame))
        allBooksFrameButton.pack(pady=5)
        bookbutton = tk.Button(self.mainFrame, text="Lookup a book", width='15', height='4',
                               command=lambda: self.raise_frame(self.lookupbooksFrame))
        bookbutton.pack(pady=5)
        topbookFrameButton = tk.Button(self.mainFrame, text="Check Out Top 10 Books", width='15', height='4',
                                       command=lambda: self.raise_frame(self.topbookFrame))
        topbookFrameButton.pack(pady=5)
        genreFrameButton = tk.Button(self.mainFrame, text="Lookup book by genre", width='15', height='4',
                                     command=lambda: self.raise_frame(self.genresFrame))
        genreFrameButton.pack(pady=5)
        ratingFrameButton = tk.Button(self.mainFrame, text="Rate your books", width='15', height='4',
                                      command=lambda: self.raise_frame(self.ratingsFrame))
        ratingFrameButton.pack(pady=5)

    def create_add_books_screen(self):
        tk.Label(self.addBookFrame, text="Add New Book").pack()
        tk.Label(self.addBookFrame, text="Book Title").pack()
        self.bookTitle = tk.Entry(self.addBookFrame)
        self.bookTitle.pack()
        tk.Label(self.addBookFrame, text="Add Author").pack()
        tk.Label(self.addBookFrame, text="First then Last").pack()
        self.val_authorFirst = tk.Entry(self.addBookFrame)
        self.val_authorFirst.pack()
        self.val_authorLast = tk.Entry(self.addBookFrame)
        self.val_authorLast.pack()
        tk.Label(self.addBookFrame, text="Add Genre").pack()
        self.val_genre = tk.Entry(self.addBookFrame)
        self.val_genre.pack()
        tk.Label(self.addBookFrame, text="Add Book Type").pack()
        self.val_book_type = tk.Entry(self.addBookFrame)
        self.val_book_type.pack()
        tk.Label(self.addBookFrame, text="Add Read (0=unread & 1=read)").pack()
        self.val_read_status = tk.Entry(self.addBookFrame)
        self.val_read_status.pack()
        tk.Label(self.addBookFrame, text="Add Summary").pack()
        self.val_summary = tk.Entry(self.addBookFrame)
        self.val_summary.pack()
        submitButton = tk.Button(self.addBookFrame, text="Submit", command=lambda: self.add_your_books())
        submitButton.pack()
        mainMenuButton = tk.Button(self.addBookFrame, text="Back To Menu",command=lambda: self.raise_frame(self.mainFrame))
        mainMenuButton.pack()

    def create_lookup_screen(self):
        tk.Label(self.lookupbooksFrame, text="Lookup Book").pack()
        self.bookEntry = tk.Entry(self.lookupbooksFrame)
        self.bookEntry.pack()
        loadbooks = tk.Button(self.lookupbooksFrame, text="Sumbit", command=self.book_lookUp)
        loadbooks.pack()
        self.bookText = tk.Text(self.lookupbooksFrame, height=20, width=60, )
        self.bookText.pack()
        mainMenuButton = tk.Button(self.lookupbooksFrame, text="Back To Menu", command=lambda: self.raise_frame(self.mainFrame))
        mainMenuButton.pack()

    def create_top_books_screen(self):
        tk.Label(self.topbookFrame, text="Top 10 Most Read Books this Year").pack()
        tk.Label(self.topbookFrame, text="According to Goodreads").pack()
        self.topbookText = tk.Text(self.topbookFrame, height=20, width=60, )
        self.topbookText.pack()

        loadtopbooks = tk.Button(self.topbookFrame, text="Load Top 10", command=self.add_topbooks_text)
        loadtopbooks.pack()
        mainMenuButton = tk.Button(self.topbookFrame, text="Back To Menu", command=lambda: self.raise_frame(self.mainFrame))
        mainMenuButton.pack()

    def create_genre_screen(self):
        tk.Label(self.genresFrame, text="Lookup Genre").pack()
        self.genreEntry = tk.Entry(self.genresFrame)
        self.genreEntry.pack()
        loadgenrebooks = tk.Button(self.genresFrame, text="Search Books by Genre", command=self.genre_lookUp)
        loadgenrebooks.pack()
        self.genreText = tk.Text(self.genresFrame, height=20, width=60, )
        self.genreText.pack()
        mainMenuButton = tk.Button(self.genresFrame, text="Back To Menu", command=lambda: self.raise_frame(self.mainFrame))
        mainMenuButton.pack()

    def create_bookshelf_screen(self):
        tk.Label(self.allBooksFrame, text="Your online bookshelf").pack()
        self.allbookText = tk.Text(self.allBooksFrame, height=20, width=60, )
        self.allbookText.pack()

        loadBookshelf = tk.Button(self.allBooksFrame, text="Load Bookshelf", command=self.add_books_text)
        loadBookshelf.pack()
        mainMenuButton = tk.Button(self.allBooksFrame, text="Back To Menu", command=lambda: self.raise_frame(self.mainFrame))
        mainMenuButton.pack()

    def create_rating_screen(self):
        tk.Label(self.ratingsFrame, text="Book Title").pack()
        self.bookTitleR = tk.Entry(self.ratingsFrame)
        self.bookTitleR.pack()
        tk.Label(self.ratingsFrame, text="Date 'YYYY-MM_DD'").pack()
        self.dateR = tk.Entry(self.ratingsFrame)
        self.dateR.pack()
        tk.Label(self.ratingsFrame, text="Star Rating 1-5").pack()
        self.starsR = tk.Entry(self.ratingsFrame)
        self.starsR.pack()
        tk.Label(self.ratingsFrame, text="Any Comments").pack()
        self.commentsR = tk.Entry(self.ratingsFrame)
        self.commentsR.pack()
        submitButton = tk.Button(self.ratingsFrame, text="Submit", command=lambda: self.add_rating())
        submitButton.pack()

        tk.Label(self.ratingsFrame, text="View Your Ratings").pack()
        self.ratingText = tk.Text(self.ratingsFrame, height=20, width=60, )
        self.ratingText.pack()

        loadRatings = tk.Button(self.ratingsFrame, text="Load All Ratings", command=self.add_rating_text)
        loadRatings.pack()
        mainMenuButton = tk.Button(self.ratingsFrame, text="Back To Menu", command=lambda: self.raise_frame(self.mainFrame))
        mainMenuButton.pack()

    def add_your_books(self):
        title = self.bookTitle.get()
        authorFirst = self.val_authorFirst.get()
        authorLast = self.val_authorLast.get()
        genre = self.val_genre.get()
        bookType = self.val_book_type.get()
        readStatus = self.val_read_status.get()
        summary = self.val_summary.get()

        if not helpers.validate_book(title, authorFirst, authorLast, genre):
            print("Please enter in all information")
            return


        new_book_id = db.addBook(
            self.conn,
            title,
            authorFirst,
            authorLast,
            genre,
            bookType,
            readStatus,
            summary
        )
        if new_book_id:
            print("New book added")
        for e in (self.bookTitle, self.val_authorFirst, self.val_authorLast, self.val_genre, self.val_book_type, self.val_read_status, self.val_summary):
            e.delete(0, tk.END)

    def add_rating(self):
        title = self.bookTitleR.get()
        date = self.dateR.get()
        stars = self.starsR.get()
        comments = self.commentsR.get()

        if not helpers.validate_rating(stars):
            print("Please enter in all information")
            self.bad_input()
            return

        if not helpers.validate_date(date):
            print("date must follow YYYY-MM-DD")
            return
        new_rating_id = db.add_rating(
            self.conn,
            title,
            date,
            stars,
            comments
        )
        if new_rating_id:
            print("New rating added")
        for e in (self.bookTitleR, self.dateR, self.starsR, self.commentsR):
            e.delete(0, tk.END)


    # Bookshelf frame raaaaaaa

    def add_books_text(self):
        rows = db.bookdisplay(self.conn)
        self.allbookText.delete(1.0, tk.END)
        for row in rows:
            title, author_first, author_last, genre, summary = row

            self.allbookText.insert(
                tk.END,
                f"Title: {title}\n"
                f"Author: {author_first}{author_last}\n"
                f"Genre: {genre}\n"
                f"Summary: {summary}\n"
                "~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~\n"

            )

    # lookup books
    def book_lookUp(self):
        book_name = self.bookEntry.get()
        self.bookText.delete(1.0, tk.END)

        rows = db.lookupbook(self.conn, book_name)
        for row in rows:
            title, author_first, author_last, summary = row
            self.bookText.insert(
                tk.END,
                f"Title: {title}\n"
                f"Author: {author_first} {author_last}\n"
                f"Summary: {summary}\n"
            )

    def add_topbooks_text(self):
        # db.topbooks(conn)
        rows = db.rankingDisplay(self.conn)

        for row in rows:
            rank, title, author_name, genre_name, summary = row

            self.topbookText.insert(
                tk.END,
                f"Rank: {rank}\n"
                f"Title: {title}\n"
                f"Author Name: {author_name}\n"
                f"Genre: {genre_name}\n"
                f"BookType: {summary}\n"
                "~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~\n"

            )

    # organize by genre

    def genre_lookUp(self):
        genre_name = self.genreEntry.get()
        self.genreText.delete(1.0, tk.END)

        rows = db.genrechoise(self.conn, genre_name)
        for (title,) in rows:
            self.genreText.insert(
                tk.END,
                f"Title: {title}\n"
            )

    # rating omg why this take so long helpppp

    def add_rating_text(self):
        self.ratingText.delete("1.0", tk.END)
        rows = db.ratingDisplay(self.conn)

        for row in rows:
            book_id, title, date, stars, comments = row

            self.ratingText.insert(
                tk.END,
                f"ID: {book_id}\n"
                f"Title: {title}\n"
                f"Date: {date}\n"
                f"Stars: {stars}\n"
                f"Comments: {comments}\n"
                "~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~\n"

            )

    


