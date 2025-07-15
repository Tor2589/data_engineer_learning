# ML_Confusion Matrix -> It is a table that is used in classification problems to assess where errors in the model were made.
'''
The rows represent the actual classes the outcomes should have been. While the columns represent the predictions we have made.
Using this table it is easy to see which predictions are wrong.
'''

import numpy as  np
import matplotlib.pyplot as plt
from sklearn import metrics

actual = np.random.binomial(1,.9,size = 100)
predicted = np.random.binomial(1,.9,size = 100)

confusion_matrix = metrics.confusion_matrix(actual,predicted)

cm_display = metrics.ConfusionMatrixDisplay(confusion_matrix = confusion_matrix, display_labels=['sagar','tor'])
cm_display.plot()
plt.show()





























