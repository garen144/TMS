import sqlite3
import bcrypt

def create_connection():
    """ create a database connection to a SQLite database """
    conn = None
    try:
        conn = sqlite3.connect('contacts.db')
        return conn
    except sqlite3.Error as e:
        print(e)
    return conn

def create_user(username, password):
    """ create a new user """
    conn = create_connection()
    if conn is None:
        return False

    hashed_password = bcrypt.hashpw(password.encode('utf-8'), bcrypt.gensalt())

    try:
        c = conn.cursor()
        c.execute("INSERT INTO users (username, password) VALUES (?, ?)", (username, hashed_password))
        conn.commit()
        return True
    except sqlite3.IntegrityError: # Username already exists
        return False
    except sqlite3.Error as e:
        print(e)
        return False
    finally:
        conn.close()

def verify_user(username, password):
    """ verify user credentials """
    conn = create_connection()
    if conn is None:
        return False

    try:
        c = conn.cursor()
        c.execute("SELECT password FROM users WHERE username = ?", (username,))
        result = c.fetchone()
        if result is None:
            return False

        hashed_password = result[0]
        return bcrypt.checkpw(password.encode('utf-8'), hashed_password)
    except sqlite3.Error as e:
        print(e)
        return False
    finally:
        conn.close()

def add_contact(phone_number, truck_type, address, tonnage):
    """ add a new contact """
    conn = create_connection()
    if conn is None:
        return False

    try:
        c = conn.cursor()
        c.execute("INSERT INTO contacts (phone_number, truck_type, address, tonnage) VALUES (?, ?, ?, ?)",
                  (phone_number, truck_type, address, tonnage))
        conn.commit()
        return True
    except sqlite3.Error as e:
        print(e)
        return False
    finally:
        conn.close()

def get_all_contacts():
    """ get all contacts """
    conn = create_connection()
    if conn is None:
        return []

    try:
        c = conn.cursor()
        c.execute("SELECT * FROM contacts")
        return c.fetchall()
    except sqlite3.Error as e:
        print(e)
        return []
    finally:
        conn.close()

def delete_contact(contact_id):
    """ delete a contact """
    conn = create_connection()
    if conn is None:
        return False

    try:
        c = conn.cursor()
        c.execute("DELETE FROM contacts WHERE id = ?", (contact_id,))
        conn.commit()
        return True
    except sqlite3.Error as e:
        print(e)
        return False
    finally:
        conn.close()

def search_contacts(tonnage=None, location=None):
    """ search for contacts """
    conn = create_connection()
    if conn is None:
        return []

    try:
        c = conn.cursor()
        query = "SELECT * FROM contacts WHERE 1=1"
        params = []
        if tonnage:
            query += " AND tonnage >= ?"
            params.append(tonnage)
        if location:
            query += " AND address LIKE ?"
            params.append(f"%{location}%")

        c.execute(query, params)
        return c.fetchall()
    except sqlite3.Error as e:
        print(e)
        return []
    finally:
        conn.close()

def create_tables(conn):
    """ create tables in the database """
    try:
        c = conn.cursor()
        c.execute("""
            CREATE TABLE IF NOT EXISTS users (
                id INTEGER PRIMARY KEY,
                username TEXT NOT NULL UNIQUE,
                password TEXT NOT NULL
            );
        """)
        c.execute("""
            CREATE TABLE IF NOT EXISTS contacts (
                id INTEGER PRIMARY KEY,
                phone_number TEXT,
                truck_type TEXT,
                address TEXT,
                tonnage REAL
            );
        """)
    except sqlite3.Error as e:
        print(e)

def init_database():
    conn = create_connection()
    if conn is not None:
        create_tables(conn)
        conn.close()
    else:
        print("Error! cannot create the database connection.")

if __name__ == '__main__':
    init_database()
