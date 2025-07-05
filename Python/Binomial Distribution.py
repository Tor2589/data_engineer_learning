# Binomial Distribution

from numpy import random as r
import seaborn as sns
import matplotlib.pyplot as  plt
x = r.binomial(n=10, p=0.5, size = 10)
print(x)

sns.displot(x)
plt.show()



#Difference Between Normal and Binomial Distribution ->
#The main difference is that normal distribution is continous whereas binomial is discrete,
#but if there are enough data points it will be quite similar to normal distribution with certain loc and scale.

data = {
  "normal": r.normal(loc=50, scale=5, size=1000),
  "binomial": r.binomial(n=100, p=0.5, size=1000)
}

sns.displot(data, kind="kde")

plt.show()
