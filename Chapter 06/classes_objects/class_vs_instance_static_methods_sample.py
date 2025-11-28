class Person:
    c_order_of_name = "first_last"

    def __init__(self, fname, lname):
        self.i_first_name = fname
        self.i_last_name = lname

    def get_name(self):
        if Person.c_order_of_name == "first_last":
            return self.i_first_name + " " + self.i_last_name

    @classmethod
    def get_name_order(cls):
        return cls.c_order_of_name

    @staticmethod
    def get_name_separated(fullname, order):
        names = fullname.split()
        if Person.c_order_of_name == order:
            return f"first name: {names[0]} last name: {names[1]}"


if __name__ == "__main__":
    p1 = Person("John", "Woe")
    print(p1.get_name())
    print(Person.get_name_order())
    print(Person.get_name_separated(p1.get_name(), Person.get_name_order()))
