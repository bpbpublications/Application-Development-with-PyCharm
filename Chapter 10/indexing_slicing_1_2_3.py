import numpy as np

# %%
x = np.array([1, 2, 3, 4, 5])
y = np.array([[1, 2, 3], [3, 4, 5], [4, 5, 6]])


# %% indexing cell
print(x[2])  # 2nd element in 1-D array
print(y[0])  # 0th row from 2-D array
print(y[2])  # 2nd row from 2-D array
print(y[1, :])  # 2nd row from 2-D array
print(y[:, 1])  # 1st column from 2-D array
print(y[1, 0])  # element from 1st row and 0th column
print(y[2, 2])  # element from end row and 2nd column

# %% slicing cell 1

print(x[1:3])  # Elements from index 1 to 3
print(x[:2])  # First 2 elements:
print(x[::2])  # Every second element:
print(x[2::])  # Last three elements
print(x[::-1])  # Reverse the array:

# %% slicing cell 2
print (y)
print(y[0:2, 1:3])  # Rows 0-1, Columns 1-2
print(y[:, 0])      # All rows, column 0
print(y[:, 0:2])      # All rows for column 0-1
print(y[1:, 1:])    # Rows 1-end, Columns 1-end