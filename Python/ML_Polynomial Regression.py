# ML_Polynomial Regression
'''
Regression is a type of Supervised Machine Learning that tries to find the relationship between input (X) and output (Y).
Simple Linear Regression → straight-line relationship
Equation: y = mx + c
Imagine predicting salary (y) based on years of experience (x):
Experience: 1   2   3   4
Salary:    30  40  50  60

But what if data looks like a curve, not a line?
| X (Age) | Y (Insurance Claim %) |
| ------- | --------------------- |
| 20      | 10                    |
| 30      | 30                    |
| 40      | 70                    |
| 50      | 60                    |
| 60      | 40                    |
This is non-linear, and straight lines fail.
So we use Polynomial Regression, which can curve to fit data:

y = b0 + b1·x + b2·x² + b3·x³ + ... + bn·xⁿ
That’s why it’s called polynomial (powers of x).
'''

import matplotlib.pyplot as plt
import numpy as np

x = [1,2,3,5,6,7,8,9,10,12,13,14,15,16,18,19,21,22]
y = [100,90,80,60,60,55,60,65,70,70,75,76,78,79,90,99,99,100]

mymodel = np.poly1d(np.polyfit(x,y,3))
myline = np.linspace(1,22,100)

plt.scatter(x, y)
plt.plot(myline, mymodel(myline))
plt.show()

futurevalue = mymodel(23)
print(futurevalue)


#--------------------------------------------------with Sk learn-----------------------------------------
from sklearn.preprocessing import PolynomialFeatures
from sklearn.linear_model import LinearRegression

# Data
x = np.array([1,2,3,5,6,7,8,9,10,12,13,14,15,16,18,19,21,22]).reshape(-1, 1)
y = np.array([100,90,80,60,60,55,60,65,70,70,75,76,78,79,90,99,99,100])

# Transform input to polynomial features
poly = PolynomialFeatures(degree=3)
x_poly = poly.fit_transform(x)

# Fit Linear Regression model
model = LinearRegression()
model.fit(x_poly, y)

# Prepare smooth X values for plotting
x_line = np.linspace(1, 22, 100).reshape(-1, 1)
x_line_poly = poly.transform(x_line)  # Must transform this too

# Predict using the trained model
y_line_pred = model.predict(x_line_poly)

# Plot
plt.scatter(x, y, color='blue', label='Original Data')
plt.plot(x_line, y_line_pred, color='red', label='Polynomial Curve (degree 3)')
plt.legend()
plt.show()

# Step 5: Predict future value for x=23
future = np.array([[23]])
future_poly = poly.transform(future)
future_value = model.predict(future_poly)

print(f"Predicted value at x=23: {future_value[0]:.2f}")



































































