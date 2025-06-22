# Modules

# A module is just a file with Python code (.py) that we can import and use in other Python files

#Built in module
# math
# random
# datetime
# os
# sys
# pandas
# csv
# numpy

# Different way to import
# import math
# from math import sqrt
# import math as mt

def greet (name):
    print (f"Running from imported via import keyword{name}")

def add(a,b):
    print (a+b)

if __name__ == "__main__":
    greet("Running from modules directly without imports")
    add(1,2)
