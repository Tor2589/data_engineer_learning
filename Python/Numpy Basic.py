# NumPy - Basic

import numpy as np

print(np.__version__)
arr = np.array([1,2,3,4,5])
print(arr)
print(arr[1])          # Print index wise
print(arr[1]+[2])      # Will return value of 3rd index
print(arr[1]+ arr[2])  # Will sum of the value
print(arr.size)        # Print size of array
print(type(arr))       # Print type of array
print(arr.dtype)       # Print type of array data
arr = np.array(("\n",1,2,3,4,5)) #We can also use tuple to create array

#0D array
arr0 = np.array(42)
print("\n",arr0)

#1D array
arr1 = np.array([1,2,3,4,5])
print("\n",arr1)

#2D array
arr2 = np.array([[1,2,3,4,5],[6,7,8,9,0]])
print("\n",arr2)

#3D array
arr3 = np.array([[[1,2,3,4,5],[6,7,8,9,0],[11,22,33,44,55]]])
print("\n",arr3)

print(arr3.ndim)  # Print dimension of array

#Create array with dimension
arrD = np.array([1,2,3,4,5],ndmin=5)    # ndmin to declare dimension and ndim to check dimension
print(arrD)
print(arrD.ndim)


#Creating array with defined data type

narr = np.array(["A","B","C","D","E"], dtype = "S")  # This will store each value as byte and give output as [b'A' b'B' b'C' b'D' b'E']
print(narr)

# Converting Data

oldarr = np.array([1.1,2.2,3.3,4.4,5.5])
print(oldarr)
newarr = oldarr.astype("i")
print(newarr)

arr = np.array([1, 0, 3])
newarr = arr.astype(bool)
print(newarr)
print(newarr.dtype)






























