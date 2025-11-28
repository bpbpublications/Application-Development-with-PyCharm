import sqlite3

conn = sqlite3.connect("basic_sql_testdb.db")
cursor = conn.cursor()

stud_update_sql = """UPDATE students SET  \
                            fullname = 'Michiel Horon' \
                            WHERE student_id = 100;"""

cursor.execute(stud_update_sql)
conn.commit()

updated_student_sql = """SELECT * FROM students \
                                WHERE student_id = 100"""

cursor.execute(updated_student_sql)
print(cursor.fetchall())

conn.close()
