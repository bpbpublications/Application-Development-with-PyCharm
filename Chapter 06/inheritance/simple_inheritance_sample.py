class Person:
    def __init__(self, name, gender):
        self.i_name = name
        self.i_gender = gender

    def print_me(self):
        print(f"{self.i_name, self.i_gender}")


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

    def print_me2(self):
        print(f"{self.i_name, self.i_gender, self.i_grade}")


if __name__ == "__main__":
    e = Employee("John Woe", "Male", "111-100")
    e.print_me()

    s = Student("Helen Caine", "Female", "10")
    s.print_me()
    s.print_me2()
