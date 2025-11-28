class Person:
    def __init__(self, fname, lname, address):
        self.i_first_name = fname
        self.i_last_name = lname
        self.i_address_ins = self.Address(address)

    def __str__(self):
        return f"{self.i_first_name} {self.i_last_name}\n{self.i_address_ins}"

    # inner class
    class Address:
        def __init__(self, address):
            self.i_address = address

        def __str__(self):
            return f"{self.i_address}"


if __name__ == "__main__":
    p1 = Person("John", "Woe", "123-656 Nicolas St, Paris, France")
    print(p1)
    # direct access to the inner class methods and attributes is also allowed
    print(p1.i_address_ins)
