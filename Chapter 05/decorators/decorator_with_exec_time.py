import time
import math

# decorator to calculate exec time
def calc_exec_time(func_as_arguement):

    def _calc_exec_time (*args, **kwargs):
        start_time = time.time()
        func_as_arguement(*args, **kwargs)
        end_time = time.time()
        print("Total exec time by : ", func_as_arguement.__name__, end_time - start_time)

    return _calc_exec_time

@calc_exec_time
def calc_factorial(num):
    print(math.factorial(num))

# calling the function.
calc_factorial(1000)