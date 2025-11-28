import numpy as np
from numpy import genfromtxt

# %%
in_arr = genfromtxt('ch10-data/data.csv', delimiter=',')
arr = np.abs(in_arr)

# %%
arr[arr < 10] = 0

# %%
arr = np.round(arr, 2)

# %%
np.savetxt('ch10-data/output.csv', arr, delimiter=",",fmt='%s')
