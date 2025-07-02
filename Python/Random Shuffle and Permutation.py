# Random Shuffle and Permutation

import numpy as np

x = np.random.shuffle(np.array([1,2,3,4]))  # This will give o/p as none bcz shuffle dont return new array so assignment wont work
print(x)
#--------------------other way-------------

from numpy import random as r
import numpy as np                       # Added this to make import look simple

arr = np.array([1,2,3,4])
r.shuffle(arr)                            # As we have imported random seperately we can use it directly without writing [numpy.] unlike above example
print(arr)                      # This will work bcz we are shuffeling change the original array and printing same


# Permutation -> The permutation() method returns a re-arranged array (and leaves the original array un-changed).

x1 = np.random.permutation(np.array([11,22,33,44]))  
print(x1)


x2 = np.array([10,20,30,40])  # Both the example will work as it dosent change the og array
r.permutation(x2)                           
print(x2)
