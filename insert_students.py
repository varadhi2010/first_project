import sqlite3

conn = sqlite3.connect('school.db')
cursor = conn.cursor()

students = [
    ('Aarav', 'Grade 5', 10),
    ('Diya', 'Grade 6', 12),
    ('Rohan', 'Grade 4', 8)
]

cursor.executemany('INSERT INTO students (name, grade, attendance) VALUES (?, ?, ?)', students)

conn.commit()
conn.close()
