# Pandas Replacing Data
'''
 fillna() — Replacing Missing Values
Used to fill/replace NaN values with custom values, like:
a fixed value
a mean/median/mode
forward/backward filling
values from another column or row
e.g.-> df.fillna(value=None, method=None, axis=None, inplace=False, limit=None)
'''

import pandas as pd
import numpy as np

data = {'A': [1, 2, np.nan, 4],
    'B': [np.nan, 5, 6, np.nan]
        }

mydata = pd.DataFrame(data)
print(mydata)             # Dataset

new1 = mydata.fillna(0)   # Replacing nan with fixed value as 0
print("\n",new1)

new2 = mydata["A"].fillna(1) # Replacing nan with 1 only in column A
print("\n",new2)

new3 = mydata.ffill()      # Replacing with last known values
print("\n",new3)
'''
old output
     A    B
0  1.0  NaN
1  2.0  5.0
2  NaN  6.0
3  4.0  NaN

New Output
      A    B
0  1.0  NaN               # here the B column first value is NaN because it is the first value and dont have last known value
1  2.0  5.0
2  2.0  6.0
3  4.0  6.0
'''

new4 = mydata.bfill()         # Replacing with next known values
print("\n OLD DATA \n",mydata)
print("\n NEW DATA \n",new4)
'''
 OLD DATA 
      A    B
0  1.0  NaN
1  2.0  5.0
2  NaN  6.0
3  4.0  NaN

 NEW DATA 
      A    B
0  1.0  5.0
1  2.0  5.0
2  4.0  6.0
3  4.0  NaN    # Here the B column last value is Nan because it is the last value and dont have next known value
'''

new5 = mydata.fillna(mydata.mean())      # filling data with mean value of their column
new6 = mydata["A"].fillna(mydata["A"].mean())      # filling data of specific column with mean value of their column
print("\n DATA BEFORE MEAN \n",mydata)
print("\n DATA AFTER MEAN \n",new5)
print("\n DATA AFTER MEAN \n",new6)

new7 = mydata.fillna(mydata.median())      # filling data with median value of their column
print("\n DATA BEFORE MEDIAN \n",mydata)
print("\n DATA AFTER MEIDAN \n",new7)  # Same as mean there is median will replace with middle value

new8 = mydata.fillna(mydata.mode())      # filling data with MODE value of their column
print(mydata.mode())                    #  # → If data = [1, 2, 4], no duplicate → returns lowest = 1.0 if data is not duplicate it will take frist not matching value
print("\n DATA BEFORE MODE \n",mydata)  # in case of multiple mean mode etc we can use [0] like -> df["Calories"].fillna(df["Calories"].mode()[0], inplace=True)
print("\n DATA AFTER MODE \n",new8)  # Same as mean there is MODE will replace with most occuring value
'''
 DATA BEFORE MODE 
      A    B
0  1.0  NaN
1  2.0  5.0
2  NaN  6.0
3  4.0  NaN

 DATA AFTER MODE 
      A    B
0  1.0  5.0
1  2.0  5.0
2  4.0  6.0
3  4.0  NaN
  MODE DATA
     A    B
0  1.0  5.0
1  2.0  6.0
2  4.0  NaN
'''














