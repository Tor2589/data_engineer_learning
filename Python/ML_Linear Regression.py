# ML_Liner Regression
'''
The term regression is used when we try to find the relationship between variables.
In Machine Learning, and in statistical modeling, that relationship is used to predict the outcome of future events.
What is Linear Regression?
Linear regression is a statistical method used to find the relationship between two variables by fitting a straight line through the data.
This line can be used to predict future values.
formulal for straight line -> y=mx+c
y = predicted output (e.g. weight)
x = input (e.g. height)
m = slope → how steep the line is
c = intercept → where the line crosses the y-axis
r = Correlation Coefficient -> Measures the strength and direction of the linear relationship between x and y.
P = value -> Measures the probability that the observed relationship (slope) is due to random chance.
std_err = Standard Error of the Slope -> Measures how accurately the slope is estimated.

slope, intercept, rvalue, pvalue, stderr = stats.linregress(x, y)

| Variable    | What It Is                                             | Why It Matters                           |
| ----------- | ------------------------------------------------------ | ---------------------------------------- |
| `slope`     | The **m** in y = mx + c                                | Line’s steepness                         |
| `intercept` | The **c** in y = mx + c                                | Where line crosses y-axis                |
| `rvalue`    | Correlation coefficient **(r)**                        | Strength & direction of the relationship |
| `pvalue`    | P-value for testing if slope is significantly non-zero | Statistical significance                 |
| `stderr`    | Standard error of the estimated slope                  | How precise the slope estimate is        |

'''

import numpy as np
import matplotlib.pyplot as plt
from scipy import stats
from sklearn.linear_model import LinearRegression


x = [5,7,8,7,2,17,2,9,4,11,12,9,6]
y = [99,86,87,88,111,86,103,87,94,78,77,85,86]

# Linear regression
m, c, r, p, std_err = stats.linregress(x, y)   # m = slope, c = intercept

# Linear equation: y = m*x + c
def linear_equation(x):
    return m * x + c

# Create predicted y values using the equation
y_predicted = list(map(linear_equation, x))

# Plotting
plt.scatter(x, y, color='blue', label='Actual Data')   # Original data points
plt.plot(x, y_predicted, color='red', label='Regression Line (y = mx + c)')  # Regression line
plt.xlabel('X values')
plt.ylabel('Y values')
plt.title('Linear Regression: y = mx + c')
plt.legend()
plt.grid(True)
plt.show()

# Predict future values
future = linear_equation(15)
print("Linear Regression ",future)

#--------------------------------------------Linear Regression using sklearn ----------------------------------

# Data
a = [5,7,8,7,2,17,2,9,4,11,12,9,6]
b = [99,86,87,88,111,86,103,87,94,78,77,85,86]

# Convert x and y to numpy arrays and reshape x for sklearn
A = np.array(a).reshape(-1, 1)  # sklearn expects 2D array for X
B = np.array(b)

# Create and train the model
model = LinearRegression()
model.fit(A, B)

# Get slope and intercept
m = model.coef_[0]       # slope
c = model.intercept_     # intercept

# Predict y values for original x (to draw the regression line)
B_predicted = model.predict(A)

# Plotting
plt.scatter(A, B, color='blue', label='Actual Data')
plt.plot(A, B_predicted, color='red', label='Regression Line (y = mx + c)')
plt.xlabel('A values')
plt.ylabel('B values')
plt.title('Linear Regression using sklearn')
plt.legend()
plt.grid(True)
plt.show()

# Predict future value (e.g. a = 15)
future = model.predict(np.array([[15]]))  # 2D array required
print(f" SKLearn Linear REegression Predicted value when a=15: {future[0]:.2f}")




















































