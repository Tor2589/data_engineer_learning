# ML_Grid Search
'''
Grid Search is a method to find the best parameters for a machine learning model.
When we train a model like LogisticRegression, DecisionTree, or RandomForest, they have settings (called hyperparameters).
We don't know which setting gives the best accuracy — so Grid Search tries all combinations and finds the one that works best.
e.g->
| Hyperparameter      | Possible Values |
| ------------------- | --------------- |
| `max_depth`         | \[3, 4, 5]      |
| `min_samples_split` | \[2, 3]         |
Now grid search will try all possible outcome
(3, 2)
(3, 3)
(4, 2)
(4, 3)
(5, 2)
(5, 3)
It trains a model with each combination and picks the one with the best score (like highest accuracy or lowest error).
'''

from sklearn.datasets import load_iris
from sklearn.model_selection import GridSearchCV
from sklearn.tree import DecisionTreeClassifier

data = load_iris()
X = data.data         # Features (sepal length, sepal width, etc.)
y = data.target 

param_grid = {
    'max_depth': [3, 4, 5],
    'min_samples_split': [2, 3]
}

grid = GridSearchCV(DecisionTreeClassifier(), param_grid, cv=5)
grid.fit(X, y)

print(grid.best_params_)   # Best combination
print(grid.best_score_)    # Best accuracy achieved
