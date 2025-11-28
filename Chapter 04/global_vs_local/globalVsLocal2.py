# variable defined as global


def print_me():
    city = "New York"
    print("Accessing inside a function:" + city)

print_me()
#following line will give an error
print("Accessing outside a function:" + city)
