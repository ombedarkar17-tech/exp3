import mysql.connector
from mysql.connector import Error

try:
    connection = mysql.connector.connect(
        host="localhost",
        user="root",
        password="root",
    )
    if connection.is_connected():
        cursor = connection.cursor()

        # Create Database
        cursor.execute("CREATE DATABASE IF NOT EXISTS LibraryDB")
        print("Database created successfully")

        # Connect database
        connection.database = "LibraryDB"
        print("Connected to LibraryDB")

        # Create Table
        create_books = """
            CREATE TABLE IF NOT EXISTS Books (
                BookID INT PRIMARY KEY,
                Title VARCHAR(100),
                Author VARCHAR(50),
                Price INT
            )
        """
        cursor.execute(create_books)
        print("Table Books created successfully")

        # Check the table exists
        cursor.execute("SHOW TABLES")
        for table in cursor.fetchall():
            print(table)

        # Drop Table
        cursor.execute("DROP TABLE IF EXISTS Books")
        print("Table Books dropped successfully")

        # Check again (Books should be gone)
        cursor.execute("SHOW TABLES")
        print(cursor.fetchall())

except Error as e:
    print(f"Error Occurred - {e}")

finally:
    if 'connection' in locals() and connection.is_connected():
        cursor.close()
        connection.close()