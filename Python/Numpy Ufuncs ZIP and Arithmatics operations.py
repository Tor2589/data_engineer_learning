# Numpy ufuncs

# ufuncs is universal function and they are NumPy functions that operate on the ndarray object.
a = [1,2,3]
b = [4,5,6]

c = [a[i]+b[i] for i in range(len(a))]   #Without ufuncs
print(c)


# With ufuncs
import numpy as np
d = np.add(a,b)
print(d)

e = zip(a,b)     # Zip, zip return iterator not the list or in other format of datatype
print(list(e))    # So we have to specify data type in which we want the data to be returned

x = [21,22,23]
y = [31,32,33]
z = zip(x,y)
print(dict(z))

# Arithmatics
a = np.array([10, 20, 30])
b = np.array([40, 50, 60])
print(np.add(b, a))  
print(np.subtract(b, a))  
print(np.multiply(a, b))
print(np.power(a, 2))
print(np.mod(b, a))

# Logs
arr = np.arange(1, 10)
print(np.log2(arr))

#Summation
arr1 = np.array([9, 9, 9])
arr2 = np.array([8, 8, 8])
newarr = np.sum([arr1, arr2])
print(newarr)
newarr1 = np.sum([arr1, arr2], axis = 1)
print(newarr1)

# Products
pro = np.array([1,2,3,4])
x = np.prod(pro)    # prod will do 4x3x2x1
print(x)

arr1 = np.array([1, 2, 3, 4])
arr2 = np.array([5, 6, 7, 8])
y = np.prod([arr1, arr2])  # prod will do 1x2x3x4x5x6x7x8
print(y)

z = np.prod([arr1, arr2], axis = 1)  # Upon adding axis the prod will do 1x2x3x4 and 5x6x7x8
print(z)

# Difference

q = np.array([1, 5, 5, 0])
r = np.diff(q)
print(r)

r = np.diff(q, n=2) # by adding n we can perform multiple loop on difference. Here it is 2
print(r)

#  LCM -> Lowest Common Multiple

num1 = 5
num2 = 8

lcm1 = np.lcm(num1, num2)
print(lcm1)

arr1 = [1,2,3]
lcm2 = np.lcm.reduce(arr1)
print(lcm2)

#GCD -> Greatest Common Devisor or HCF -> Highest common factor

no1 = 3
no2 = 6
gcd1 = np.gcd(no1,no2)
print(gcd1)

no3 = np.array([20,8,32,36,16])
gcd2 = np.gcd.reduce(no3)
print(gcd2)

# Trigonometry

x = np.sin(32)
print(x)

x1 = np.sin(np.pi)
print(x1)

x2 = np.sin(np.pi/2)
print(x2)

xarr = np.array([np.pi/2, np.pi/3, np.pi/4, np.pi/5])
x3 = np.sin(xarr)
print(x3)

#Convert Degrees Into Radians
x4 = np.deg2rad(xarr)
print(x4)

#Convert Radians into Degrees
x5 = np.rad2deg(xarr)
print(x5)

# Finding Angles

a1 = 1.0
x6 = np.arcsin(a1)
print(x6)

x7 = np.arccos(a1)
print(x7)

x8 = np.arctan(a1)
print(x8)

#Hypotenues
base = 3
perp = 4
z1 = np.hypot(base, perp)
print(z1)

# Hyperbolic
x = np.sinh(np.pi/2)
print(x)

arr = np.array([np.pi/2, np.pi/3, np.pi/4, np.pi/5])
x = np.cosh(arr)
print(x)

#Finding angles from values of hyperbolic sine, cos, tan.
x = np.arcsinh(1.0)
print(x)

#----------------------------Set operations---------------------------
# Unique Array -> To find unique
arr = np.array([1, 1, 1, 2, 3, 4, 5, 5, 6, 7,7,8,8])
x = np.unique(arr)
print(x)

# Union Array -> To find the unique values of two arrays
arr1 = np.array([1, 2, 3, 4])
arr2 = np.array([3, 4, 5, 6])
newarr = np.union1d(arr1, arr2)
print(newarr)

# Intersection -> To find only the values that are present in both arrays
arr1 = np.array([1, 2, 3, 4])
arr2 = np.array([3, 4, 5, 6])
newarr = np.intersect1d(arr1, arr2)
print(newarr)

# Difference  -> To find only the values in the first set that is NOT present in the seconds set
set1 = np.array([1, 2, 3, 4])
set2 = np.array([3, 4, 5, 6])
set3 = np.setdiff1d(set1, set2)
print(set3)












































