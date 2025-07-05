#Pareto distribution
'''
The Pareto distribution (also called the power law distribution) is used to model situations where:
A small number of causes lead to a large portion of the effect.

🔥 "80/20 Rule"
20% of customers generate 80% of revenue

20% of features cause 80% of bugs

20% of websites get 80% of traffic

20% of rich people hold 80% of the wealth

This is Pareto distribution in action.'''

from numpy import random
import matplotlib.pyplot as  plt
import seaborn as sns

x = random.pareto(a=2, size=(2, 3))
print(x)
sns.displot(x)
plt.show()
