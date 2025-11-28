from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker, Session
from orm_create_mapped_db_tables import Student, Sibling

engine = create_engine('sqlite:///sqlalchemy_testdb.db', echo=True)

Session = sessionmaker(bind=engine)
session = Session()

stud1 = Student(fullname='Mike Horon', gender='M', grade=10,
            children=[Sibling(fullname="abc1"),
                      Sibling(fullname="abc2")])
session.add(stud1)
session.commit()

with session.begin():
    try:
        session.add_all([
            Student(student_id=101, fullname='Fatima Golanez',
                    gender='F', grade=10,
                    children=[Sibling(fullname="abc3")]),
            Student(fullname='Jack Lee', gender='M', grade=9,
                    children=[Sibling(fullname="abc4"),
                              Sibling(fullname="abc5")])
        ])
    except:
        session.rollback()
        raise
    else:
        pass
        #session.commit()
