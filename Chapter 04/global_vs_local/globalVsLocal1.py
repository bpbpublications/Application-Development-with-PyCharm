# variable defined as global
city = "New York"

def print_me():
    print("Accessing inside a function:" + city)

print_me()
print("Accessing outside a function:" + city)
