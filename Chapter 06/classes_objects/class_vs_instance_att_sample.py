
class Person:
    c_order_of_name = "first_last"

    def __init__(self, fname, lname):
        self.i_first_name = fname
        self.i_last_name = lname

if __name__ == "__main__":
    p1 = Person("John","Woe")
    print(f"p1 instance attributes: {p1.i_first_name}, "
          f"{p1.i_last_name}")
    print(f"Class attribute: {Person.c_order_of_name}")

