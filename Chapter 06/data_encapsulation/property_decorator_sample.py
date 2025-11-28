class Person:
    __name_order = "first_last"
    def __init__(self, fname, lname):
        self.__first_name = fname
        self.__last_name = lname

    def __str__(self):
        return f"{self.first_name} {self.last_name} "

    @property
    def first_name(self):
        return self.__first_name

    @property
    def last_name(self):
        return self.__last_name

    @first_name.setter
    def first_name(self, fname):
        self.__first_name = fname

    @last_name.setter
    def last_name(self, lname):
        self.__last_name = lname


if __name__ == "__main__":
    p1 = Person("John", "Woe")
    print(p1)
    p1.last_name = "Caine"
    print(p1.last_name)

