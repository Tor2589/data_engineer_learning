# Rounding
'''
truncation
fix
rounding
floor
ceil
'''

import numpy as np

a = np.trunc([-3.1233,5.66788979874])
print(a)

b = np.fix([-3.1233,5.66788979874])
print(b)

c = np.around([-3.1233,5.66788979874])
print(c)

e = np.floor([-3.1233,5.66788979874])
print(e)

f = np.ceil([-3.1233,5.66788979874])
print(f)
