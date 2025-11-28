from abc import ABC, abstractmethod


class Person(ABC):
    def welcome(self):
        print("Hello from a method implemented in the abstract class")

    @abstractmethod
    def print_me(self):
        pass


class Employee(Person):
    def __init__(self, name, gender, emp_id):
        self.i_employee_id = emp_id
        self.i_name = name
        self.i_gender = gender

    def print_me(self):
        print(f"{self.i_name, self.i_gender, self.i_employee_id}")


class Student(Person):
    def __init__(self, name, gender, grade):
        self.i_grade = grade
        self.i_name = name
        self.i_gender = gender

    def print_me(self):
        print(f"{self.i_name, self.i_gender, self.i_grade}")


if __name__ == "__main__":
    e = Employee("John Woe", "Male", "111-100")
    e.welcome()
    e.print_me()

    s = Student("Helen Caine", "Female", "10")
    s.print_me()
