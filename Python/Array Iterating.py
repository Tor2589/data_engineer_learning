# Array Iterating

import numpy as np

#1D array
arr = np.array([1,2,3,4,5,6,7,8,9,0])
for x in arr:
    print(x)

#2D array
aarr = np.array([[1,2,3,4,5],[11,22,33,44,55]])
for x in aarr:
    for y in x:
        print(y)

#3D array
aaarrr = np.array([[[1, 2, 3], [4, 5, 6]], [[7, 8, 9], [10, 11, 12]]])
for x in aaarrr:
    for y in x:
        for z in y:
            print(z)

#Iterating with nditer()
arr = np.array([[[1, 2], ["a", 4.5]], [['s', 6], [7, 8]]])

for x in np.nditer(arr):
    print(x)

#Iterating with Different data type to chagne the data type ->
#We can use op_dtypes argument and pass it the expected datatype to change the datatype of elements while iterating.
#NumPy does not change the data type of the element in-place (where the element is in array)
#so it needs some other space to perform this action, that extra space is called buffer, and in order to enable it in nditer() we pass flags=['buffered'].
ari = np.array([1,2,3,4,5])
for x in np.nditer(ari, flags = ['buffered'], op_dtypes = ['S']):
    print(x)

ars = np.array([[1,2,3,4],[11,22,33,44]])

for x in np.nditer(ars[0:2,::2]):   #for x in np.nditer(ars[:,::2]):
    print(x)

# Enumerate Iteration->
#Sometimes we require index of element while iterating so there enumerate iteration can be used

earr = np.array([1,2,3,4,5,6])
for a,b in np.ndenumerate(earr):
    print(a,b)










































