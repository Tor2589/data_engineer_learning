#Matplotlib is a low level graph plotting library in python that serves as a visualization utility.

import matplotlib.pyplot as plt
import numpy as np

xpoint = np.array([0,10])
ypoint = np.array([0,10])

# Plotting With Line
plt.plot(xpoint,ypoint)
plt.show()

# Plotting Without Line
plt.plot(xpoint,ypoint,'o')
plt.show()

# Plotting multiple lines
xpoints = np.array([1, 2, 6, 8])
ypoints = np.array([3, 8, 1, 10])
plt.plot(xpoints, ypoints)
plt.show()

# Default X-Points
# If we do not specify the points on the x-axis, they will get the default values 0, 1, 2, 3 etc., depending on the length of the y-points.
ypoints = np.array([3, 8, 1, 10])
plt.plot(ypoints)
plt.show()
