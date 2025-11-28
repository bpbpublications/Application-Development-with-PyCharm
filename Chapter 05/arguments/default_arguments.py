
def add_to (num1, initial_sum = 0):
    return initial_sum + num1


print(add_to(5))
print((add_to(4,10)))
print(add_to(5, add_to(5)))
