# Array Join -> 
#Joining means putting contents of two or more arrays in a single array.
#In SQL we join tables based on a key, whereas in NumPy we join arrays by axes.
#We pass a sequence of arrays that we want to join to the concatenate() function, along with the axis. If axis is not explicitly passed, it is taken as 0.
# Axis ->axis tells NumPy which direction to apply the operation.

#axis=0 → Operate down the rows (column-wise)
#axis=1 → Operate across the columns (row-wise)
#axis=0 → "vertical" (↓)
#axis=1 → "horizontal" (→)


import numpy as  np

ar1 = np.array([1,2,3])
ar2 = np.array([3,4,5])

ar3 = np.concatenate((ar1,ar2))
print(ar3)


a1 = np.array([[1,2,3],[4,5,6]])
a2 = np.array([[7,8,9],[11,12,13]])
a3 = np.concatenate((a1,a2), axis = 1)
print(a3)


#Stack

s1 = np.array([1,2,3])
s2 = np.array([4,5,6])
s3  = np.stack((s1,s2), axis = 1)
print(s3)

s1 = np.array([1,2,3])
s2 = np.array([4,5,6])
s3  = np.stack((s1,s2))
print(s3)


#Hstack -> hstack() to stack along rows.

h1 = np.array([11,22,33])
h2 = np.array([44,55,66])
h3  = np.hstack((h1,h2))
print(h3)

#Vstack -> hstack() to stack along rows.

c1 = np.array([111,222,333])
c2 = np.array([444,555,666])
c3  = np.vstack((c1,c2))
print(c3)

#Dstack -> hstack() to stack along rows.

d1 = np.array([10,20,30])
d2 = np.array([60,50,40])
d3  = np.dstack((d1,d2))
print(d3)






































