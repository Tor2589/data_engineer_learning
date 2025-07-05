#Numpy Random

# Pseudo Random ->Random numbers generated through a generation algorithm are called pseudo random.
# True Random -> random data from some outside source like keystrokes, mouse movements, data on network etc

import numpy as np

x = np.random.randint(12)
print(x)

#Other way of using import
from numpy import random as r

x = r.randint(5)
print(x)

#------------------------------------------------------------#

from numpy import random

a = random.randint(10)  # Will return int value from defined range
print(a)

a = random.randint(10 , size = 10)  # Will return int value from defined range defined size times
print(a)

a = random.randint(10 , size = (10,5))  # Will return int value from defined range defined size times with array
print(a)

a = random.rand() # Will return float value from 0.0 to 1
print(a)

a = random.rand(3) # Will return float value from 0.0 to 1 by defined times
print(a)

a = random.rand(3,2) # Will return float value from 0.0 to 1 by defined times with array
print(a)

#---------------------------------------------------------------#

# Generate random number from given list or choice
x = random.choice([1,2,3,4,5,6,7,8,9,0])
print("Random number from choice is : ",x)

x = random.choice([1,2,3,4,5,6,7,8,9,0], size = 3)
print("Random number from choice is : ",x)

x = random.choice([1,2,3,4,5,6,7,8,9,0], size = (3,5))
print("Random number from choice is : ",x)

#-------------------------------------------------------------------#

# Data Distribution

from numpy import random as r

x = r.choice([1,2,3,4],p=[0.1,0.3,0.6,0.0], size = 50)   #Sum should be 1 not less nor greater, 0.0 will never occur
print(x)

x = r.choice([1,2,3,4],p=[0.1,0.3,0.6,0.0], size = (5,10))   #Sum should be 1 not less nor greater, 0.0 will never occur
print(x)





































