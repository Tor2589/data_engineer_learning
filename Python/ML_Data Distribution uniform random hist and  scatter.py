# ML_ Data Distribution

import numpy as np
import matplotlib.pyplot as plt

x = np.random.uniform(1,10,100)
print(x)
plt.hist(x)
plt.show()

y = np.random.normal(1,10,100)
print(y)
plt.hist(y)
plt.show()

plt.scatter(x,y)
plt.show()
