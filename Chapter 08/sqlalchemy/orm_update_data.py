from sqlalchemy import create_engine
from sqlalchemy.orm import Session
from orm_create_mapped_db_tables import Student

engine = create_engine('sqlite:///sqlalchemy_testdb.db', echo=True)

with Session(engine, autobegin=False) as session:
    session.begin()
    query = session.query(Student)

    student = query.filter(Student.student_id == 1).first()
    student.fullname = "Michael Horon"
    session.commit()


    #For the bulk updates
    session.begin()
    query2 = session.query(Student).filter(Student.gender == "M")
    query2.update({Student.fullname: "Mr. "+Student.fullname},
                  synchronize_session= False)
    session.commit()
