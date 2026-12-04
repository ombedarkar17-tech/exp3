"""
import csv
from pathlib import Path

file_path = Path(__file__).with_name("countries.csv")

with open(file_path, mode="r", newline="", encoding="utf-8") as csvfile:
    data = csv.reader(csvfile, delimiter=",")
    for row in data:
        print(row)
"""

"""""""""
import mysql.connector
from mysql.connector import Error

try:
    connection = mysql.connector.connect(
        host='localhost',
        database='employeedb',
        user='root',
        password='root'
    )
    if connection.is_connected():
        cursor = connection.cursor()
        INSERT_QUERY = ""INSERT INTO Employees
(FirstName, LastName, Email, Salary, Gender, DepartmentID)
VALUES (%s, %s, %s, %s, %s, %s)""
        data_to_insert = [
            ('Rahul', 'Sharma', 'Aahul@gmail.com', 70000, 'M', 1),
            ('Vriya', 'Verma', 'Vriya@gmail.com', 60000, 'F', 2),
            ('Omit', 'Patel', 'Omit@gmail.com', 55000, 'M', 3)
        ]
        cursor.executemany(INSERT_QUERY, data_to_insert)
        connection.commit()
     
except Error as e:
    print(f"Error occurred: {e}")

finally:
    if 'connection' in locals() and connection.is_connected():
        cursor.close()
        connection.close()
"""""""""

"""
import csv
from pathlib import Path

file_path = Path(__file__).with_name("countries.csv")

with open(file_path, mode="r", newline="", encoding="utf-8") as csvfile:
    data = csv.reader(csvfile, delimiter=",")
    for row in data:
        print(row)
"""


import mysql.connector
from mysql.connector import Error

try:
    connection = mysql.connector.connect(
        host='localhost', 
        database='employeedb',
        user='root',
        password='root'
    )
    """"""""""  """
    if connection.is_connected():
        cursor = connection.cursor()
        query = "update Employees set Salary = 80000 where FirstName = 'Rahul'"
        cursor.execute(query)
        connection.commit() 
    """"""
except Error as e:
    print(f"Error occurred: {e}")

finally:
    if 'connection' in locals() and connection.is_connected():
        cursor.close()
        connection.close()