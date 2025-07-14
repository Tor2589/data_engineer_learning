#ML_Logistic Regression
'''
Logistic regression aims to solve classification problems. It does this by predicting categorical outcomes,
unlike linear regression that predicts a continuous outcome.
In the simplest case there are two outcomes, which is called binomial, an example of which is predicting if a tumor is malignant or benign
'''

import numpy as np
from sklearn import linear_model

x = np.array([3.78, 2.44, 2.09, 0.14, 1.72, 1.65, 4.92, 4.37, 4.96, 4.52, 3.69, 5.88]).reshape(-1,1)  # Size of a tumor
y = np.array([0, 0, 0, 0, 0, 0, 1, 1, 1, 1, 1, 1]) # 1 = cancer, 0 = no cancer

test = linear_model.LogisticRegression()
test.fit(x,y)

predict = test.predict(np.array([3.46]).reshape(-1,1))
print(predict) # we are predicting if tumor is 3.46 then it will be cancer or not
