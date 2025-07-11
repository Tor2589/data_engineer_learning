# Matplotlib Label

import matplotlib.pyplot as plt
import numpy as np

import matplotlib
print(matplotlib.rcParams['font.family'])  # To check for downloaded font

x = np.array([1,2,3,3,4])
y = np.array([1,2,2,5,1])

plt.plot(x,y, c = 'r', ls = 'dotted',linewidth = '10')

myfont = {'family':'sans-serif','color':'blue','size':'12'}

plt.title("The Game Changer", fontdict=myfont)
plt.xlabel("Sagar",loc = 'left')
plt.ylabel("Torpedo")
plt.grid()
plt.grid(axis = 'x')
plt.grid(axis = 'y')
plt.grid(color = 'green', linestyle = '--', linewidth = 0.5)
#plt.subplot(2, 1, 1)
plt.show()
