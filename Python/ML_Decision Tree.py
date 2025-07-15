#ML_Decision Tree
'''
To make a decision tree, all data has to be numerical.
We have to convert the non numerical columns 'Nationality' and 'Go' into numerical values.
Pandas has a map() method that takes a dictionary with information on how to convert the values.
{'UK': 0, 'USA': 1, 'N': 2}
Means convert the values 'UK' to 0, 'USA' to 1, and 'N' to 2.
'''

import pandas as pd
from sklearn import tree
from sklearn.tree import DecisionTreeClassifier
import matplotlib.pyplot as plt

# All data should be numeric in order to perform decision table
df = pd.read_csv('DataForDecisionTree.csv')
print(df)
# Converting nationality data in numeric column using map keyword
d = {'UK':0,'USA': 1, 'N': 2}
df['Nationality'] = df['Nationality'].map(d)
# Converting Go data in numeric column using map keyword
d1 = {'NO':0,'YES': 1}
df['Go'] = df['Go'].map(d1)
print(df) # Numerically Converted data
# Define feature and target columns -> Feature is columns that we try to predict from, Target is column with the value we will predict
features = ['Age', 'Experience', 'Rank', 'Nationality'] # Feature columns
target = ['Go']                                         # Target column
X = df[features]
Y = df[target]
# Now creating tree
dtree = DecisionTreeClassifier() # Create model
dtree = dtree.fit(X,Y)           # Train model
tree.plot_tree(dtree, feature_names=features)  #syntax -> tree.plot_tree(model_name, feature_names=feature_list) can add ,class_names=['NO', 'YES'], filled=True after feaure to make easy read
plt.show()
# We can also predict using tree
print(dtree.predict([[50,25,8,0]])) # Written in two [[]] because predict expect 2D array

