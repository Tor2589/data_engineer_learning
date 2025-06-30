#Searching Sort and Filter Arrays

import numpy as np

arr = np.array([1,2,3,4,5,6,7,8,9])

sa = np.where(arr == 1)   # Checking if 1 is present if present it will return index of that valuue
print(sa)

sa2 = np.where(arr%2 ==0)  # Here we are using modulus which return remainder 
print(sa2)

# Search sort

sarr = np.array([11,22,33,44,55])
newsarr = np.searchsorted(sarr,31)  # Find the index where the value will be inserted keeping sort order
print(newsarr)

newsarr = np.searchsorted(sarr,31, side='right')  # Find the index where the value will be inserted keeping sort order from right side
print(newsarr)

newsarr = np.searchsorted(sarr,[31,21,5])  # Find the index where the multiple value will be inserted keeping sort order
print(newsarr)


# Sort Array

narr = np.array([5,3,7,1,6,7,9,8])
sorteda = np.sort(narr)
print (sorteda)

alarr = np.array(['banana', 'cherry', 'apple'])
sortedaa = np.sort(alarr)
print (sortedaa)

# Filter Array

oldarray = np.array([1,2,3,4,5,6])

filterdarray = []

for x in oldarray:
    if x > 4:
        filterdarray.append(True)
    else:
        filterdarray.append(False)

a1 = oldarray[filterdarray]
print(a1)


testarray = np.array([1,2,3,4,5,6])   # Rewrite whole in one line using numpy filter
t1 = testarray[testarray > 4]
print(t1)


t2 = np.array([1,2,3,4,5,6])    # Other way of writing same code
filtera = t2 > 4
newresult = t2[filtera]
print(newresult)


































