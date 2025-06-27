import numpy as np

#Indexing
arr11 = np.array([[[1, 2, 3], [4, 5, 6]], [[7, 8, 9], [10, 11, 12]]])
print(arr11.ndim)
print(arr11)
print(arr11[0][1][2])

#Slicing
a1 = np.array([1,2,3,4,5])
print(a1)
print(a1[1:3])     # will exclude end index
print(a1[:3])
print(a1[2:])      # will not exclude end
print(a1[-3:-1])   #  -1 index will be excluded

a2 = np.array([1,2,3,4,5,6,7,8,9,0])
print(a2[2:8:2])           #include start value exclude end value same as above
print(a2[::2])     # Return every 2nd element
print(a2[::3])     # Return every 3rd element
print(a2[::4])     # Return every 4th element


arr2 = np.array([[1, 2, 3, 4, 5], [6, 7, 8, 9, 10]])
print(arr2[0:2, 2])    #syntax is: arr2[row_slice, column_index], 0:2 → means rows 0 and 1 not 2 because stop is exclusive, 2 → means column index  
print(arr2[0:2, 1:4])
