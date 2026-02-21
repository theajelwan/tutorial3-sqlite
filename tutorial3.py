# -*- coding: utf-8 -*-
"""
Created on Sat Feb 21 19:28:16 2026

@author: theaj
"""

import sqlite3

conn = sqlite3.connect("students.db")


conn.execute("PRAGMA foreign_keys = ON;")

cursor = conn.cursor()


cursor.execute("DROP TABLE IF EXISTS grades;")
cursor.execute("DROP TABLE IF EXISTS registered_courses;")
cursor.execute("DROP TABLE IF EXISTS student;")


cursor.execute("""
CREATE TABLE student (
    student_id INTEGER PRIMARY KEY,
    name TEXT NOT NULL,
    age INTEGER
)
""")

cursor.execute("""
CREATE TABLE registered_courses (
    student_id INTEGER,
    course_id TEXT,
    FOREIGN KEY (student_id) REFERENCES student(student_id)
)
""")


cursor.execute("""
CREATE TABLE grades (
    student_id INTEGER,
    course_id TEXT,
    grade REAL,
    FOREIGN KEY (student_id) REFERENCES student(student_id)
)
""")



students = [
    (1, "Alice", 20),
    (2, "Bob", 22),
    (3, "Charlie", 21)
]
cursor.executemany("INSERT INTO student VALUES (?, ?, ?)", students)

registered = [
    (1, "EECE350"),
    (1, "EECE320"),
    (2, "EECE350"),
    (3, "EECE330")
]
cursor.executemany("INSERT INTO registered_courses VALUES (?, ?)", registered)

grades_data = [
    (1, "EECE350", 85),
    (1, "EECE320", 92),
    (2, "EECE350", 78),
    (3, "EECE330", 88),
    (3, "EECE350", 91)
]
cursor.executemany("INSERT INTO grades VALUES (?, ?, ?)", grades_data)

conn.commit()


cursor.execute("""
SELECT student_id, course_id, MAX(grade) as max_grade
FROM grades
GROUP BY student_id
""")

print("MAX grade for each student (student_id, course_id, max_grade):")
for row in cursor.fetchall():
    print(row)


student_to_check = 1
cursor.execute("""
SELECT student_id, AVG(grade) as avg_grade
FROM grades
WHERE student_id = ?
""", (student_to_check,))

print("\nAverage grade for student_id =", student_to_check)
print(cursor.fetchone())


conn.close()
print("\nDone! Database saved as students.db")