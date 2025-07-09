#Matplotlib Lines

import matplotlib.pyplot as plt
import numpy as np

y = np.array([5,10,20,25])

plt.plot(y)                                     # Default line
plt.show()

plt.plot(y, linestyle = 'dotted')               # Dotted Lines
plt.show()

plt.plot(y, linestyle = 'dashed')               # Dashed Lines
plt.show()

'''
linestyle can be written as ls
dotted can be written as :
dashed can be written as --
solid' (default)	'-'	
'dotted'	':'	
'dashed'	'--'	
'dashdot'	'-.'	
'None'	'' or ' '
'''

plt.plot(y, ls = ':')                      # Shorter version
plt.show()

plt.plot(y, linewidth = '20.5')       # Line width
plt.show()

plt.plot(y, color = 'r')               #  Line color
plt.show()

plt.plot(y, c = 'hotpink')             #  Line  color short version
plt.show()

#  Multiple  lines -> We can add as many lines as you like by simply adding more plt.plot() functions:


y1 = np.array([3, 8, 1, 10])
y2 = np.array([6, 2, 7, 11])

plt.plot(y1)
plt.plot(y2)

plt.show()

# Multiple lines

x1 = np.array([0, 1, 2, 3])
y1 = np.array([3, 8, 1, 10])
x2 = np.array([0, 1, 2, 3])
y2 = np.array([6, 2, 7, 11])

plt.plot(x1, y1, x2, y2)
plt.show()



