#Seaborn

from matplotlib import pyplot as plt
import seaborn as sb
import numpy as np

arr = np.array([0,1,2,3,4,5])
sb.displot(arr)    # will show graph
plt.show()

sb.displot(arr, kind="kde")  # will show liner graph
plt.show()
