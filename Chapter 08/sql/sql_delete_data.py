import sqlite3

conn = sqlite3.connect("basic_sql_testdb.db")
cursor = conn.cursor()

student_update_sql = """DELETE FROM students \
                        WHERE fullname='John Wu';"""

cursor.execute(student_update_sql)
conn.commit()

query_students_sql = """SELECT * FROM students """

cursor.execute(query_students_sql)
print(cursor.fetchall())

conn.close()