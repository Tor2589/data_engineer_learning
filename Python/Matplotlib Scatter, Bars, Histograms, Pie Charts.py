# Matplotlib Scatter, Bars, Histograms, Pie Charts

#Scatter
import numpy as np
import matplotlib.pyplot as plt

x = np.array([4,5,2,1])
y = np.array([9,1,2,5])
plt.scatter(x,y)

x = np.array([1,2,5,8])
y = np.array([0,8,4,1])
plt.scatter(x,y)

plt.show()

x1 = np.random.randint(100, size=(100))
y1 = np.random.randint(100, size=(100))
colors = np.random.randint(100, size=(100))
sizes = 10 * np.random.randint(100, size=(100))

plt.scatter(x1, y1, c=colors, s=sizes, alpha=0.5, cmap='nipy_spectral')

plt.colorbar()

plt.show()

#Bars

x = np.array(["A", "B", "C", "D"])
y = np.array([3, 8, 1, 10])

plt.bar(x,y)
plt.show()

x = np.array(["A", "B", "C", "D"])
y = np.array([3, 8, 1, 10])

plt.barh(x, y)
plt.show()

# Histogram

x = np.random.normal(170, 10, 10)
plt.hist(x)
plt.show()

# PieChart

y = np.array([35, 25, 25, 15])

plt.pie(y)
plt.show()

y = np.array([35, 25, 25, 15])
mylabels = ["Apples", "Bananas", "Cherries", "Dates"]

plt.pie(y, labels = mylabels,startangle = 90)
plt.show()

y = np.array([35, 25, 25, 15])
mylabels = ["Apples", "Bananas", "Cherries", "Dates"]
myexplode = [0.2, 0, 0, 0]

plt.pie(y, labels = mylabels, explode = myexplode,shadow = True)
plt.legend(title = "Four Fruits:")
plt.show() 







































