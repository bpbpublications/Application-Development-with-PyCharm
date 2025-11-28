import sqlite3

conn = sqlite3.connect("basic_sql_testdb.db")
cursor = conn.cursor()

add_stud1_sql = """INSERT INTO students VALUES \
                    (100, "Mike Horon","M", 10);"""

add_stud2_sql = """INSERT INTO students \
                    (student_id, fullname, gender, grade) \
                    VALUES (101, "John Wu","M", 10);"""

add_stud_general_sql = """INSERT INTO students VALUES (?,?,?,?);"""

cursor.execute(add_stud1_sql)
cursor.execute(add_stud2_sql)
cursor.execute(add_stud_general_sql, \
               (102, "Fatima Golanez", "F", 10))

more_students = [(110, "Jack Lee", "M", 9), \
                 (111, "Sue Shen", "F", 8)]
for item in more_students:
    cursor.execute(add_stud_general_sql, item)

conn.commit()
conn.close()
