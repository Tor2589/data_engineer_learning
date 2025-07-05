#Chi Square Distribution ->

from numpy import random as r
import matplotlib.pyplot as  plt
import seaborn as sns

x = r.chisquare(df=2, size=100)
print(x)
#df=2 means it's based on the sum of squares of 2 standard normal variables
#Output: All values will be ≥ 0, and skewed right

sns.displot(x)
plt.show()
