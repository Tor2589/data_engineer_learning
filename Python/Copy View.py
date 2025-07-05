#Copy View

import numpy as np


#Copy -> Make a copy, change the original array, and display both arrays:
arr = np.array([1,2,3,4,5,6,7,8,9])
x = arr.copy()
print(x)
x[1] = 1
print(x)
print(arr)   #The copy SHOULD NOT be affected by the changes made to the original array vice versa


#View
arr1 = np.array([11,21,31,41,51,61,71,81,91])
y = arr1.view()
y[0] = 1
print(y)
print(arr1)  #The original array SHOULD be affected by the changes made to the view.

#Check if Array Owns its Data
arr = np.array([1, 2, 3, 4, 5])

x = arr.copy()
y = arr.view()
                                   #.base tells us where the data is coming from.
print(x.base)                      #If .base is None → it means the array owns its own data.
print(y.base)                      #If .base is not None → it means the array is a view (a shallow copy), and it’s linked to another array's memory.
print(arr.base)


