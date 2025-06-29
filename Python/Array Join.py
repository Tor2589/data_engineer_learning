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
a3 = np.concatenate((a1,a2), axis = 0)
print(a3)

