#Exponential Distribution ->
'''The exponential distribution describes the time between events in a process where events happen continuously and independently at a constant average rate.
Real-life examples:
Time between two customer arrivals at a bank.
Time until a lightbulb burns out.
Time between earthquakes in a region.
Time until a server request comes in.
It answers the question:
“How long will I wait until the next event occurs?”'''

from numpy import random as r
import matplotlib.pyplot as  plt
import seaborn as sns

x = r.exponential(scale = 2, size =(3,2))
print(x)
sns.displot(x)
plt.show()

#This means the average time between events is 2 (because scale=2)
#Values are mostly near 0–4, but some will be large due to the long tail
