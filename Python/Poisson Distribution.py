#Poisson Distribution -> It estimates how many times an event can happen in a specified time.
#e.g. If someone eats twice a day what is the probability he will eat thrice?

import numpy.random as r
import matplotlib.pyplot as plt
import seaborn as sns

x = r.poisson(lam = 2, size = 5)
print(x)

sns.displot(x)
plt.show()

