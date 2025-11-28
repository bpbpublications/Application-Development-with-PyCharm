import numpy
import numpy as np

# %%
N = 50
x1 = np.array([1, 2, 3], numpy.float16)
x2 = np.arange(1, 100, 5, numpy.int8)

y1 = np.random.uniform(-5,5,size = 4)
y2 = np.random.randint(N, size=(20, 30))

# %%
print("data types = {}, {}, {}".format(x1.dtype,
                                       x2.dtype, y2.dtype))

#%%
print("mean={}, abs={}, round={}"
      .format(y1.mean(), np.abs(y1), y1.round(2)))

#%%
print("min={}, max={}, shape={}, size = {}"
      .format(y2.min(), y2.max(), y2.shape, y2.size))

#%%
y2_reshaped = np.reshape(y2,(100,6))
print("min={}, max={}, shape={}, size = {}"
      .format(y2_reshaped.min(), y2_reshaped.max(),
              y2_reshaped.shape, y2_reshaped.size))