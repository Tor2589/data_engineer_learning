# Array in Python
#1. from array import array
#2. numpy
#Feature	array module	numpy.array
#Supports dtype?	❌ No	✅ Yes
#Mixed types?	❌ No (must be same)	✅ Yes with dtype=object
#Strings?	❌ Only single chars	✅ Full strings
#Performance	✅ Fast for numbers	✅ Fast + powerful

from array import array           #This is numeric only array no string supported, #'i' ->  Integer 'f' -> Float 'u'->  Unicode char (Python 2 only)
x = array('i', [1, 2, 3, 4, 5])
print(x)
print(x[0])  #print value at 0th index
x.append(6)  # insert value 6 at last
print(x)
x.insert(2, 100) #insert value 100 at 2nd index
print(x)
x.remove(3) #remove value 3
print(x)
x.pop(5)
print(x)


arr = array('i', [10, 20, 30])  #All in one Real life example
arr.append(40)
arr.insert(1, 15)
print("Array Elements:")
for item in arr:
    print(item)

#Array with -> numpy Working with large arrays/matrices, Performing mathematical and statistical operations, Accelerating computations (faster than native Python lists)

import numpy as np
newarr = np.array([9,8,7,6,5])
print("\n",newarr)

# 1D
a = np.array([11, 12, 12])

# 2D
b = np.array([[21, 22], [23, 24]])

# 3D
c = np.array([[[31], [32]], [[33], [34]]])

print(a)
print(b)
print(c)

print(b.shape) #2,2
print(b.size)  #4

print(a + 5)   #will perform action on each value o/p will be - 16,17,17       
print(a * 2)   #will perform action on each value o/p will be - 22,24,24

arr1 = np.array([10, 20, 30, 40])
print(arr1[1])       # 20
print(arr1[1:3])     # [20 30]

#Array methods
np.zeros((2, 3))        # 2x3 matrix of 0s
np.ones((2, 2))         # 2x2 matrix of 1s
np.arange(0, 10, 2)     # [0 2 4 6 8]
np.linspace(0, 1, 5)    # [0.  0.25 0.5  0.75 1. ]


a1 = np.array([[1, 2], [3, 4]])
b1 = np.array([[5, 6], [7, 8]])

print(np.dot(a1, b1))  # Matrix multiplication

arr2 = np.array([1, 2, 3, 4])
print(np.sum(arr2))     # 10
print(np.mean(arr2))    # 2.5
print(np.max(arr2))     # 4

# data = np.genfromtxt("data.csv", delimiter=",") Real Use Case in Data Engineering Reading CSV into NumPy: (though we often use Pandas) we will see this further

# As we cannot use string in array we can use numpy to Store Strings
arr = np.array(["Sagar", "Gupta", "Engineer"]) # in num py use can use string in arrya 
print(arr)
print(arr.dtype)  

arr = np.array(["Sagar", "Gupta", "Engineer"], dtype=str) #when using string in numpy array it is best practice to add dtype=str
print(arr)
print(arr.dtype)

arr = np.array(["Sagar", 25, "Engineer",True]) # if we use mixed data type then we must define dtype as object or the int here is considered as string
print(arr)
print(arr.dtype)

arr = np.array(["Sagar", 25, "Engineer",True], dtype=object) # here the string is considerd as  string and int is considered as int 
print(arr)
print(arr.dtype)





















