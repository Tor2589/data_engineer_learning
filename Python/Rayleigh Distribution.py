#Rayleigh Distribution
#The Rayleigh distribution is used to model magnitude of a 2D vector whose components are independent, normally distributed random variables.
#It gives the distribution of distances (or speeds) when the components (x and y) are random and normal.
'''
Field	Use Case
📡 Wireless Comm	Modeling signal strength with multipath fading
🧬 Physics	Wind speed, noise magnitude, vibration analysis
🧪 Simulation	Particle velocities in 2D/3D random motion'''


from numpy import random as r
import matplotlib.pyplot as  plt
import seaborn as sns

x = r.rayleigh(scale = 2, size=3)
print(x)
sns.displot(x)
plt.show()
