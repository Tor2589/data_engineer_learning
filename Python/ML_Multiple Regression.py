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

