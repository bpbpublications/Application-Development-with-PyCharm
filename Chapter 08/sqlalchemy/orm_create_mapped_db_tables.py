from typing import List

from sqlalchemy import Column, Integer, String, CHAR, ForeignKey
from sqlalchemy import create_engine
from sqlalchemy.orm import declarative_base, mapped_column, relationship, Mapped

engine = create_engine('sqlite:///sqlalchemy_testdb.db', echo=True)
Base = declarative_base()


class Student(Base):
    __tablename__ = 'students'

    student_id: Mapped[int] = mapped_column(primary_key=True)
    fullname = Column(String)
    gender = Column(CHAR(1))
    grade = Column(Integer)
    children: Mapped[List["Sibling"]] = relationship(
                        cascade="all, delete")

    def __str__(self):
        return ("id={}, fullname={}, gender={}, grade={}, sibling={}".
                format(self.student_id, self.fullname,
                       self.gender, self.grade, self.children))


class Sibling(Base):
    __tablename__ = 'siblings'

    id: Mapped[int] = mapped_column(primary_key=True)
    fullname = Column(String)
    parent_id: Mapped[int] = mapped_column(ForeignKey(
        "students.student_id", ondelete="CASCADE"))

    def __repr__(self):
        return self.fullname


Base.metadata.create_all(engine)
