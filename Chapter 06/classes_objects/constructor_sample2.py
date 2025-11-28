
class Person:
    c_inst_count = 0
    def __init__(self):
        Person.c_inst_count += 1
        print(f"a new instance (#{Person.c_inst_count}) of a Person class is created" )

if __name__ == "__main__":
    p1 = Person()
    p2 = Person()
