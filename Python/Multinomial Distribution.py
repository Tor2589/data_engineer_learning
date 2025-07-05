#Multinomial Distribution ->
#Multinomial distribution is a generalization of binomial distribution.
#It describes outcomes of multi-nomial scenarios unlike binomial where scenarios must be only one of two. e.g. dice roll outcome.
# In pvals we define the propable cause of chances

from numpy import random as r
import matplotlib.pyplot as  plt
import seaborn as sns

x = r.multinomial(n=6, pvals=[1/6,1/6,1/6,1/6,1/6,1/6])
print(x)
sns.displot(x)
plt.show()
