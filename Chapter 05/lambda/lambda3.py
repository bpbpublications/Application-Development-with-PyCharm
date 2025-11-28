
def my_anonymous_func(n):
    return lambda x: pow (x, n)


square = my_anonymous_func(2)
cube = my_anonymous_func(3)

print(square(4))
print(cube(4))
