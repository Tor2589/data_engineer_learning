# Array Shape

import numpy as np

arr = np.array([[1, 2, 3, 4], [5, 6, 7, 8]])

print(arr.shape)

arr1 = np.array([1, 2, 3, 4])

print(arr1.shape)

arr2 = np.array([1,2,3,4,5,6], ndmin = 5)
print(arr2.shape)


# Array Reshape
OLD = np.array([1,2,3,4,5,6,7,8,9,0,11,12])
print(OLD)

NEW = OLD.reshape(2,6)    # We are here converting 1d array into 2d  array where 2 indicates dimestion and 5 indicates elements
print(NEW)


NEW1 = OLD.reshape(2,3,2)  # we are converting 1d array to 3d array
print(NEW1)

NEW1 = OLD.reshape(2,3,-1)  # we are converting 1d array to 3d array with unknown dimenstion by adding -1. Pass -1 as the value, and NumPy will calculate this number for you.
print(NEW1)

#Flattening the arrays -> Means converting the multi dimension array to 1D array

arr = np.array([[1, 2, 3], [4, 5, 6]])
da = arr.reshape(-1)     # to convert from multi dimension array to 1D array pass value as -1
print(da)

