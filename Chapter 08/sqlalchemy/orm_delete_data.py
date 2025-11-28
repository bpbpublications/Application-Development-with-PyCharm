from sqlalchemy import create_engine
from sqlalchemy.orm import Session
from orm_create_mapped_db_tables import Student

engine = create_engine('sqlite:///sqlalchemy_testdb.db', echo=True)

with Session(engine, autobegin=False) as session:
    session.begin()
    query = session.query(Student)
    student = query.filter(Student.student_id == 101).first()
    session.delete(student)
    session.commit()
