#Array Split

import numpy as np

arr = np.array([1,2,3,4,5])
s1 = np.array_split(arr,3)   #Split array in three parts
print(s1)
print(s1[0])   # accessing splitted array
print(s1[1])
print(s1[2])


arr2 = np.array([[1, 2], [3, 4], [5, 6], [7, 8], [9, 10], [11, 12]])
print(arr2)
newarr = np.array_split(arr2, 3)
print(newarr)


#Hsplit ->  method to split the 2-D array into three 2-D arrays along columns.

arr = np.array([[1, 2, 3], [4, 5, 6], [7, 8, 9], [10, 11, 12], [13, 14, 15], [16, 17, 18]])
newarr = np.hsplit(arr, 3)
print(newarr)

