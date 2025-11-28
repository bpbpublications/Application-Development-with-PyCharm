class Person:
    __c_order_of_name = "first_last"

    def __init__(self, fname, lname, address, phone):
        self.i_first_name = fname
        self.i_last_name = lname
        self.__i_address = address
        self.__i_phone = phone

    def __str__(self):
        return (f"{self.i_first_name} {self.i_last_name} "
                f"is living at {self.__i_address} "
                f"with phone no {self.__i_phone}")

    @classmethod
    def __name_order(cls):
        return cls.__c_order_of_name

    def __address(self):
        return self.__i_address

    def _phone(self):
        return self.__i_phone


if __name__ == "__main__":
    p1 = Person("John", "Woe",
                "123-656 Nicolas St, Paris, France",
                "+1416-7650203")
    print(p1)
    print(p1._phone())

