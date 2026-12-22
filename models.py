from database import get_connection

def get_all_students():
    connection = get_connection()
    cursor = connection.cursor()

    cursor.execute("SELECT * FROM students")

    students = cursor.fetchall()
    connection.close()

    return students

def get_student_by_id(student_id):

    connection = get_connection()

    cursor = connection.cursor()

    cursor.execute(
        "SELECT * FROM students WHERE id = ?",
        (student_id,)
    )

    student = cursor.fetchone()

    connection.close()

    return student


def add_student(name, department, marks):

    connection = get_connection()

    cursor = connection.cursor()

    cursor.execute(
        """
        INSERT INTO students (name, department, marks)
        VALUES (?, ?, ?)
        """,
        (name, department, marks)
    )

    connection.commit()

    connection.close()

    return "Student added successfully!"



# result = add_student("Hassan Ali", "CS", 68)

# print(result)

# students = get_all_students()

# for student in students:
#     print(student)


# def update_student(student_id, name, department, marks):

#     connection = get_connection()

#     cursor = connection.cursor()

#     cursor.execute(
#         """
#         UPDATE students
#         SET name = ?, department = ?, marks = ?
#         WHERE id = ?
#         """,
#         (name, department, marks, student_id)
#     )

#     connection.commit()

#     connection.close()

#     return "Student updated successfully!"

# result = update_student(3, "Ahmed Raza", "CS", 55)

# print(result)

# student = get_student_by_id(3)

# print(student)




# def delete_student(student_id):

#     connection = get_connection()

#     cursor = connection.cursor()

#     cursor.execute(
#         "DELETE FROM students WHERE id = ?",
#         (student_id,)
#     )

#     connection.commit()

#     connection.close()

#     return "Student deleted successfully!"

# result = delete_student(3)

# print(result)

# students = get_all_students()

# for student in students:
#     print(student)


def generate_student_report():

    connection = get_connection()

    cursor = connection.cursor()

    cursor.execute("""
        SELECT
            COUNT(*) AS total_students,
            AVG(marks) AS average_marks,
            MAX(marks) AS highest_marks,
            MIN(marks) AS lowest_marks,
            SUM(CASE WHEN marks >= 50 THEN 1 ELSE 0 END) AS passed_students,
            SUM(CASE WHEN marks < 50 THEN 1 ELSE 0 END) AS failed_students
        FROM students
    """)

    report = cursor.fetchone()

    connection.close()
    return report

report = generate_student_report()

print(report)

  