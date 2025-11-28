class Person:
    c_inst_count = 0

    def __init__(self, fname, lname):
        self.first_name = fname
        self.last_name = lname
        Person.c_inst_count += 1
        print(f"a new instance (#{Person.c_inst_count}) {self.first_name} {self.last_name} is created")


if __name__ == "__main__":
    p1 = Person("John", "Woe")
    p2 = Person("Ian", "Bishop")
