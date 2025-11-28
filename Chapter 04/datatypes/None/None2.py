def print_none(name=None):
    if name is None:
       print ("Hello World")
    else:
        print("Hello World, ", name)

print_none()
print_none('Mike')
