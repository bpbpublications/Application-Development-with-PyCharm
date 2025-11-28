# variable defined as global
var = None

def print_me():
    if var is None:
       print ("No value is assigned yet")
    print(var)

print_me()

