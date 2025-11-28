class Person:
    name = "John"

    def get_name(self):
        return self.name


if __name__ == "__main__":
    p1 = Person()
    print(p1.get_name())
