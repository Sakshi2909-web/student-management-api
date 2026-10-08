import sqlite3

DATABASE_NAME = "students.db"


def get_connection():
    connection = sqlite3.connect(DATABASE_NAME)
    connection.row_factory = sqlite3.Row
    return connection


def create_table():
    connection = get_connection()

    connection.execute("""
        CREATE TABLE IF NOT EXISTS students (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            name TEXT NOT NULL,
            email TEXT NOT NULL UNIQUE,
            course TEXT NOT NULL,
            age INTEGER NOT NULL
        )
    """)

    connection.commit()
    connection.close()


def create_student(name, email, course, age):
    connection = get_connection()

    cursor = connection.execute(
        """
        INSERT INTO students (name, email, course, age)
        VALUES (?, ?, ?, ?)
        """,
        (name, email, course, age)
    )

    connection.commit()
    student_id = cursor.lastrowid
    connection.close()

    return student_id


def get_students():
    connection = get_connection()

    students = connection.execute(
        "SELECT * FROM students"
    ).fetchall()

    connection.close()

    return [dict(student) for student in students]


def get_student(student_id):
    connection = get_connection()

    student = connection.execute(
        "SELECT * FROM students WHERE id = ?",
        (student_id,)
    ).fetchone()

    connection.close()

    if student:
        return dict(student)

    return None


def update_student(student_id, name, email, course, age):
    connection = get_connection()

    cursor = connection.execute(
        """
        UPDATE students
        SET name = ?, email = ?, course = ?, age = ?
        WHERE id = ?
        """,
        (name, email, course, age, student_id)
    )

    connection.commit()
    updated = cursor.rowcount
    connection.close()

    return updated


def delete_student(student_id):
    connection = get_connection()

    cursor = connection.execute(
        "DELETE FROM students WHERE id = ?",
        (student_id,)
    )

    connection.commit()
    deleted = cursor.rowcount
    connection.close()

    return deleted