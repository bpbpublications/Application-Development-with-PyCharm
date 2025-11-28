class Person:
    __name_order = "first_last"
    def __init__(self, fname, lname):
        self.__first_name = fname
        self.__last_name = lname

    def __str__(self):
        return f"{self.__first_name} {self.__last_name} "

    @classmethod
    def get_name_order(cls):
        return cls.__name_order

    def get_first_name(self):
        return self.__first_name

    def get_last_name(self):
        return self.__last_name

    def set_first_name(self, fname):
        self.__first_name = fname

    def set_last_name(self, lname):
        self.__last_name = lname


if __name__ == "__main__":
    p1 = Person("John", "Woe")
    print(p1)
    p1.set_last_name("Caine")
    print(p1.get_last_name())

