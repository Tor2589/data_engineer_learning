#Normal (Gaussian) Distribution

from numpy import random as r

x = r.normal(size = (2,1))
print(x)

x1 = r.normal(loc = 10, scale = 2,size = (2,1))  # so the loc will be center and scale will be difference here values will be from 8 to 12
print(x1)

#Visualization of Normal Distribution
from matplotlib import pyplot as plt
import seaborn as sns

sns.displot(r.normal(size = 100), kind = "kde")
plt.show()

sns.displot(x1, kind="kde")  #Visualizing above mentioned x1 
plt.show()
