import sqlite3

conn = sqlite3.connect("basic_sql_testdb.db")
cursor = conn.cursor()

create_table_sql = """CREATE TABLE students ( 
        student_id INTEGER PRIMARY KEY, 
        fullname VARCHAR(20), 
        gender CHAR(1), 
        grade INTEGER);"""

cursor.execute(create_table_sql)

conn.close()