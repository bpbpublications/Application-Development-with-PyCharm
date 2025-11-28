# variable defined as global


def print_me():
    city = "New York"
    print("Accessing inside a function:" + city)

print_me()
print("Accessing outside a function:" + city)
