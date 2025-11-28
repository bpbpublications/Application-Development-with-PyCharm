
class Person:
    def __init__(self):
        print(f"a new instance of a Person class is created" )

    def __del__(self):
        print(f"an instance of a Person class is deleted")

if __name__ == "__main__":
    p1 = Person()
    del p1
