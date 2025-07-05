#Logistic Distribution ->

#Logistic Distribution is used to describe growth.
#Used extensively in machine learning in logistic regression, neural networks etc.

#It has three parameters:

#loc - mean, where the peak is. Default 0.
#scale - standard deviation.
#size - The shape of the returned array.

from numpy import random as r
import matplotlib.pyplot as  plt
import seaborn as sns

x = r.logistic(loc = 10, scale=2, size=2)
print(x)
sns.displot(x)
plt.show()
