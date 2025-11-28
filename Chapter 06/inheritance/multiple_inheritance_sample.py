class Person:
    def __init__(self, name, gender):
        self.i_name = name
        self.i_gender = gender

    def print_person(self):
        print(f"I am Person class and I have name and gender attributes: "
              f"{self.i_name, self.i_gender}")


class Address:
    def __init__(self, address):
        self.i_address = address

    def print_address(self):
        print(f"I am Address class & I have address attribute: "
              f" {self.i_address}")


class Employee(Person, Address):
    def __init__(self, name, gender, emp_id, address):
        self.i_employee_id = emp_id
        self.i_name = name
        self.i_gender = gender
        self.i_address = address

    def print_me(self):
        print(f"I am Employee class and I have access to all attributes"
              f"{self.i_name, self.i_gender, self.i_employee_id, self.i_address}")


if __name__ == "__main__":
    e = Employee("John Woe", "Male", "111-100",
                 "123-656 Nicolas Rue, Paris, France")
    e.print_person()
    e.print_address()
    e.print_me()
