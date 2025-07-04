#Uniform Distribution ->Used to describe probability where every event has equal chances of occuring.

from numpy import random as r
import matplotlib.pyplot as  plt
import seaborn as sns

x = r.uniform(low = 5, high=10, size=2)
print(x)

sns.displot(x)
plt.show()
