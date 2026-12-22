# first step :

# import os
# import sqlite3

# BASE_DIR = os.path.dirname(os.path.abspath(__file__))

# DB_PATH = os.path.join(BASE_DIR, "students.db")

# def get_connection():

#     connection = sqlite3.connect(DB_PATH)

#     connection.row_factory = sqlite3.Row

#     return connection


# # connection = get_connection()

# print("Database connected successfully!")

# connection.close()

# second step 

# import sqlite3

# def get_connection():
#     connection = sqlite3.connect("students.db")
#     return connection


# def create_table():
#     connection = get_connection()

#     cursor = connection.cursor()

#     cursor.execute("""
#         CREATE TABLE IF NOT EXISTS students (
#             id INTEGER PRIMARY KEY AUTOINCREMENT,
#             name TEXT NOT NULL,
#             department TEXT NOT NULL,
#             marks INTEGER NOT NULL
#         )
#     """)

#     connection.commit()
#     connection.close()

#     print("Students table created successfully!")


# create_table()

# third step

# import sqlite3

# def get_connection():
#     connection = sqlite3.connect("students.db")
#     return connection

# def insert_students():

#     connection = get_connection()

#     cursor = connection.cursor()

#     cursor.execute("""
#         INSERT INTO students (name, department, marks)
#         VALUES ('Ali Khan', 'CS', 85)
#     """)

#     connection.commit()

#     connection.close()

#     print("Student inserted successfully!")

# insert_students()


# four step

# import sqlite3

# def get_connection():
#     connection = sqlite3.connect("students.db")
#     return connection


# connection = get_connection()

# cursor = connection.cursor()

# cursor.execute("SELECT * FROM students")

# students = cursor.fetchall()

# for student in students:
#     print(student)

# connection.close()



# five step

# import sqlite3

# def get_connection():
#     connection = sqlite3.connect("students.db")
#     return connection

# def insert_multiple_students():

#     connection = get_connection()

#     cursor = connection.cursor()

#     students = [
#         ("Sara Ahmed", "IT", 72),
#         ("Ahmed Raza", "CS", 45),
#         ("Fatima Noor", "BBA", 91)
#     ]

#     cursor.executemany("""
#         INSERT INTO students (name, department, marks)
#         VALUES (?, ?, ?)
#     """, students)

#     connection.commit()

#     connection.close()

#     print("Multiple students inserted successfully!")

# insert_multiple_students()

# six step

# import sqlite3

# def get_connection():
#     connection = sqlite3.connect("students.db")
#     return connection

# def get_all_students():

#     connection = get_connection()

#     cursor = connection.cursor()

#     cursor.execute("SELECT * FROM students")

#     students = cursor.fetchall()

#     connection.close()

#     return students

# students = get_all_students()

# for student in students:
#     print(student)


# seven step

# import sqlite3

# def get_connection():
#     connection = sqlite3.connect("students.db")
#     return connection

# def get_student_by_id(student_id):

#     connection = get_connection()

#     cursor = connection.cursor()

#     cursor.execute(
#         "SELECT * FROM students WHERE id = ?",
#         (student_id,)
#     )

#     student = cursor.fetchone()

#     connection.close()

#     return student

# stdid = int(input("Enter student ID: "))
# get_student = get_student_by_id(stdid)
# print(get_student)


import sqlite3
def get_connection():
    connection = sqlite3.connect("students.db")
    return connection