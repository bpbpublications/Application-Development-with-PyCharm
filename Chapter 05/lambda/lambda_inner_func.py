def my_anonymous_func(n):
    def power_calc(x):
        return pow(x, n)

    return power_calc


square = my_anonymous_func(2)
cube = my_anonymous_func(3)

print(square(4))
print(cube(4))
