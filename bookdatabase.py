import psycopg
import csv

#Kaitlyn Valdez's final project
#Cs333
#Personal Online library Tests

#build classes

#conneciton function
def get_connection(password):
    return psycopg.connect(dbname="bookdatabase",
                    user="postgres",
                    password=password,
                    host="localhost",
                    port=5432)


#BOOKS
class Books:
    def __init__(self, book_id, title, author_id, genre_id, book_type, read_status, summary):
        self.book_id = book_id
        self.title = title
        self.author_id = author_id
        self.genre_id = genre_id
        self.book_type = book_type
        self.read_status = read_status
        self.summary = summary

#USERS

class Users:
    def __init__(self, user_name, first_name, last_name):
        self.user_name = user_name
        self.first_name = first_name
        self.last_name = last_name

#AUTHOR
class Author:
    def __init__(self, author_id, author_first, author_last):
        self.author_id = author_id
        self.author_first = author_first
        self.author_last = author_last

#GENRE
class Genre:
    def __init__(self, genre_id, genre_name):
        self.genre_id = genre_id
        self.genre_name = genre_name

#RATING
class Rating:
    def __init__(self, user_name, book_id, date, stars, comments):
        self.user_name = user_name
        self.book_id = book_id
        self.date = date
        self.stars = stars
        self.comments = comments

#LOCATION
class Location:
    def __init__(self, book_id, location, digital, shelf):
        self.book_id = book_id
        self.location = location
        self.digital = digital
        self.shelf = shelf

#TOP BOOKS
class topBooks:
    def __init__(self, ranking, title, author_name, genre_name, summary):
        self.ranking = ranking
        self.title = title
        self.author_name = author_name
        self.genre_name = genre_name
        self.summary = summary

#add genre here
def addGenre(conn, genre_name):
    cursor = conn.cursor()
    cursor.execute("""SELECT genre_id FROM genre WHERE genre_name = %s;""", (genre_name,))
    row_num = cursor.fetchone()
    if row_num:
        cursor.close()
        return row_num[0]
    cursor.execute(
        "INSERT INTO genre (genre_name) VALUES (%s) RETURNING genre_ID;",
        (genre_name,))
    new_genre_id = cursor.fetchone()[0]
    conn.commit()
    cursor.close()
    return new_genre_id


#add author goes here
def addAuthor(conn, author_first, author_last):
    cursor = conn.cursor()
    cursor.execute(
        """SELECT author_id FROM author WHERE author_first = %s AND author_last = %s;""",
        (author_first, author_last))
    row_num = cursor.fetchone()
    if row_num:
        cursor.close()
        return row_num[0]


    cursor.execute(
        """INSERT INTO AUTHOR (author_first, author_last) VALUES (%s, %s) RETURNING author_id;""",
        (author_first, author_last,))
    new_author_id = cursor.fetchone()[0]
    conn.commit()
    cursor.close()
    return new_author_id

#add book funciton goes here
def addBook(conn, title, author_first, author_last, genre_name, book_type, read_status, summary):
    author_id = addAuthor(conn, author_first, author_last)
    genre_id = addGenre(conn, genre_name)
    cursor = conn.cursor()
    cursor.execute("""SELECT book_id FROM books WHERE title = %s AND author_id = %s;""",
                   (title, author_id)
    )
    row_num = cursor.fetchone()
    if row_num:
        cursor.close()
        return row_num[0]

    else:
        cursor.execute(
            """INSERT INTO BOOKS (title, author_id, genre_id, book_type, read_status, summary) VALUES (%s, %s, %s, %s, %s, %s) RETURNING book_id;""",
            (title, author_id, genre_id, book_type, read_status, summary))
        new_book_id = cursor.fetchone()[0]
        conn.commit()
        cursor.close()
        return new_book_id

def deleteBook(conn, book_id):
    with conn.cursor() as cursor:
        cursor.execute("""DELETE FROM books WHERE book_id = %s;""",(book_id,))
        deleted = cursor.rowcount > 0
    conn.commit()
    return deleted

#add_rating funciton goes here
def add_rating(conn, title, date, stars, comments):
    cursor = conn.cursor()
    cursor.execute("""SELECT book_id FROM books WHERE title = %s;""",
                   (title,))
    temp = cursor.fetchone()
    if temp is None:
        print("Book was not found please add your book first")
        return
    bookID = temp[0]
    cursor.execute(
        """INSERT INTO RATING (book_id, title, date, stars, comments) VALUES (%s, %s, %s, %s, %s);""",
        (bookID, title, date, stars, comments))
    conn.commit()



#load csv file and insert to database
def topbooks(conn):
    cursor = conn.cursor()
    with open('topreadbooks.csv', mode='r') as file:
        reader = csv.reader(file)
        for title, author_name, genre_name, summary in reader:
            cursor.execute(
                """INSERT INTO topbooks (title, author_name, genre_name, summary) VALUES (%s, %s, %s, %s);""",
                (title, author_name, genre_name, summary)
            )
    conn.commit()
    cursor.close()

#look up genre function here
def genrechoise(conn, genre_name):
    cursor = conn.cursor()

    cursor.execute("""SELECT b.title FROM books b JOIN genre g ON b.genre_ID = g.genre_ID WHERE genre_name = %s;""",
                    (genre_name,))
    rows = cursor.fetchall()
    cursor.close()
    return rows
#lookup book  goes here
def lookupbook(conn, title):
    cursor = conn.cursor()
    cursor.execute("""SELECT b.title, a.author_first, a.author_last, b.summary FROM books b JOIN author a ON b.author_ID = a.author_ID WHERE title = %s;""",
                   (title,))
    rows = cursor.fetchall()
    cursor.close()
    return rows

#display all books
def bookdisplay(conn):
    cursor = conn.cursor()
    cursor.execute(f"SELECT b.title, a.author_first, a.author_last, g.genre_name, b.summary FROM books b JOIN author a ON b.author_ID = a.author_ID JOIN genre g on b.genre_ID = g.genre_ID",)
    rows = cursor.fetchall()
    cursor.close()
    return rows

def ratingDisplay(conn):
    cursor = conn.cursor()
    cursor.execute(f"SELECT * FROM RATING ORDER BY date DESC")
    rows = cursor.fetchall()
    cursor.close()
    return rows

def rankingDisplay(conn):
    cursor = conn.cursor()
    cursor.execute(f"SELECT * FROM TOPBOOKS")
    rows = cursor.fetchall()
    cursor.close()
    return rows

#try:
    #conn = psycopg.connect(dbname="bookdatabase",
     #                      user="postgres",
      #                     password="Cat12dogy!!!!",
#                           host="localhost",
#                           port=5432)
#    print("Connected to PostgreSQL")


#except Exception as e:
#    print("Connection failed!")
#    print(e)