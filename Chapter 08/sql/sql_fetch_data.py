import sqlite3

conn = sqlite3.connect("basic_sql_testdb.db")
cursor = conn.cursor()

query_students_sql = """SELECT * FROM students"""
cursor.execute(query_students_sql)
print(cursor.fetchone())
print(cursor.fetchmany(2))
for row in cursor:
    print(row)

query_grade_10s_sql = """SELECT * FROM students \
                            WHERE GRADE = 10"""
cursor.execute(query_grade_10s_sql)
print(cursor.fetchall())

conn.close()
