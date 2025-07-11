# ML
'''
Data Types
1. Numerical -> a) discrete data and b) continuous data
2. Categorical
3. Oridnal

Mean - The average value
Median - The mid point value
Mode - The most common value

Standard deviation measures how spread out the values in a dataset are.
A small standard deviation means the values are close to the average (mean).
A large standard deviation means the values are spread out more from the average.

| Standard Deviation  | What It Means                            |
| ------------------- | ---------------------------------------- |
| 0                   | All values are exactly the same          |
| Low (e.g., 1–3)     | Data is very consistent (less variation) |
| Medium (e.g., 4–10) | Moderate variation                       |
| High (e.g., 10+)    | Data is widely spread (not consistent)   |

Take each value → subtract the mean → square the result → take the average of all these squared differences.
standard deviation is just the square root of variance

A percentile tells you what percentage of values fall below a certain value in a dataset.

[45, 50, 55, 60, 65, 70, 75, 80, 85, 90]
If you are in the 70th percentile, it means:
You scored better than 70% of the students.
|----|----|----|----|----|----|----|----|----|----|
  10th   20th   30th     ...                100th
Each mark is a percentile
50th percentile = middle of the data (median)
90th percentile = very high value in the data

| Use Case                     | How Percentiles Help                              |
| ---------------------------- | ------------------------------------------------- |
| Exam Results (like SSC)      | “You are in the 95th percentile” → Top 5% student |
| Salaries                     | “You're earning above the 80th percentile”        |
| Health (BMI, Blood Pressure) | See if you're within normal ranges                |
| Server Latency/Response Time | “95th percentile latency” = fast 95% of the time  |

| Concept           | What It Tells You                          | Simple Example Output |
| ----------------- | ------------------------------------------ | --------------------- |
| **Variance**      | Average of squared distance from mean      | 200                   |
| **Std Deviation** | Average distance from mean (in real units) | \~14.14               |
| **Percentile**    | Ranking position (e.g., top 25%, 75%)      | 75th percentile = 40  |


'''

import  numpy as np
from scipy import stats as sc

speed = [99,86,87,88,111,86,103,87,94,78,77,85,86]

x = np.mean(speed)
print(x)

x = np.median(speed)
print(x)

x = sc.mode(speed)
print(x)

x = np.std(speed)
print(x)

x = np.percentile(speed, 75)
print(x)

'''
sort the data
P= 75/100×(n−1)=0.75×(13−1)=0.75×12=9.0
The 9th index in the sorted list is the 75th percentile.
Index:    0   1   2   3   4   5   6   7   8   9   10   11   12
Value:   77, 78, 85, 86, 86, 86, 87, 87, 88, 94, 99, 103, 111

























