# ML_Multiple Regression

import pandas as pd
from sklearn import linear_model

# Load Data
df = pd.read_csv("DataForML.csv")
print(df)

# Define Feature and Target
x = df[['Weight','Volume']]   # Features
y = df['CO2']                 # Target

# Train Linear Regression Model
test = linear_model.LinearRegression()
test.fit(x,y)

# Making Prediction
predictedCO2 = test.predict([[2300, 1300]])

print(predictedCO2)

#scale -> when data is in different units then we can change the unit by using scale
'''
The standardization method uses this formula:
z = (x - u) / s
Where z is the new value, x is the original value, u is the mean and s is the standard deviation.
If we take the weight column from the data where value is 790, and the scaled value will be:
(790 - 1292.23) / 238.74 = -2.1
'''

from sklearn.preprocessing import StandardScaler
scale = StandardScaler()
X = df[['Weight', 'Volume']]
scaledX = scale.fit_transform(X)
print(scaledX)

