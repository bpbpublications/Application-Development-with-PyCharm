from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker
from orm_create_mapped_db_tables import Student, Sibling

engine = create_engine('sqlite:///sqlalchemy_testdb.db', echo=False)

Session = sessionmaker(bind=engine)
session = Session()
query = session.query(Student)
for rec in query.all():
    print(rec)

for rec in query.filter(Student.grade ==10):
    print(rec)

for rec in query.filter(Student.student_id < 100):
    print(rec)

