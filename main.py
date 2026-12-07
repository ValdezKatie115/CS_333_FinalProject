from gui import LibraryApp
import getpass
import bookdatabase as db




if __name__ == "__main__":

    password = getpass.getpass("Password: ")

    try:
        conn = db.get_connection(password)
        print("Connection established")
        app = LibraryApp(conn)
        app.mainloop()

    except Exception as e:
        print("Could not establish connection")
        print(e)