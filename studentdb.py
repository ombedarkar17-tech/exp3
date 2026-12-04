import mysql.connector
from mysql.connector import Error

connection = None
cursor = None

try:
    connection = mysql.connector.connect(
        host="localhost",
        database="university_db",
        user="root",
        password="root",
    )

    if connection.is_connected():
        cursor = connection.cursor()
        print(f"Connected successfully to database: {connection.database}")

        # Optional: Insert into STU
        # insert_student_query = """
        #     INSERT INTO STU
        #         (STU_ID, STU_NAME, CITY, DEP_ID, GENDER, ADMISSION_YEAR)
        #     VALUES (%s, %s, %s, %s, %s, %s)
        # """
        # students_to_insert = [
        #     (11, "AARAV", "MUMBAI", 1, "MALE", 2025),
        #     (12, "DIYA", "PUNE", 2, "FEMALE", 2025),
        # ]
        # cursor.executemany(insert_student_query, students_to_insert)
        # connection.commit()

        # Optional: Insert into DEP
        # insert_dept_query = """
        #     INSERT INTO DEP (DEP_ID, DEP_NAME, HOD)
        #     VALUES (%s, %s, %s)
        # """
        # dept_values = [
        #     (6, "AIML", "DR PATIL"),
        #     (7, "ELECTRONICS", "DR JOSHI"),
        # ]
        # cursor.executemany(insert_dept_query, dept_values)
        # connection.commit()

        # Optional: Update & Delete (delete child rows in ENROLL before STU)
        # cursor.execute(
        #     "UPDATE STU SET CITY = %s WHERE STU_ID = %s",
        #     ("PANVEL", 11),
        # )
        # cursor.execute("DELETE FROM ENROLL WHERE STU_ID = %s", (11,))
        # cursor.execute("DELETE FROM STU WHERE STU_ID = %s", (11,))
        # connection.commit()

        # 3-table JOIN query for university_db
        join_query = """
            SELECT
                s.STU_ID,
                s.STU_NAME,
                s.CITY,
                c.COURSE_NAME,
                e.MARKS
            FROM STU s
            JOIN ENROLL e ON s.STU_ID = e.STU_ID
            JOIN COURSES c ON e.COURSE_ID = c.COURSE_ID
        """
        cursor.execute(join_query)
        results = cursor.fetchall()

        for row in results:
            print(row)

except Error as e:
    if connection is not None and connection.is_connected():
        connection.rollback()
    print(f"Error occurred: {e}")

finally:
    if cursor is not None:
        cursor.close()
    if connection is not None and connection.is_connected():
        connection.close()
        
         