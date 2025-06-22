# Math
import math

a = (2,2,3)
b = (-1)
c = (-6-1)
d = (3,2)

print(max(a)) # Find maximum number
print(min(a)) # Find minimum number

print(abs(b)) # convert negiavtive to positive
print(abs(c)) # perform math on negative number
print(math.fabs(-5)) # math.fabs(x) – Like abs() but always returns float ->Only use math.pow() for scientific use cases where everything needs to be float.
print(pow(*d))  # pow accepts two args as base, exponent we are passing tuple python consider as one argument so we have to unpack tuple by adding *<tuple name>
print(pow(3, 2, 4))  # (3^2) % 4 = 9 % 4 = 1
print(math.pow(2, 3))  # Output: 8.0 (ALWAYS float)


x = 3.7
y = 4

print(round(x))      # 4 → nearest
print(math.floor(x)) # 3 → always down
print(math.ceil(x))  # 4 → always up
print(math.sqrt(y))  # to find square root of number
print(math.factorial(3)) # to find factorial of a number
print(math.log(100, 10))  # to find log 
print(math.log2(8)) # and log 2
print(math.pi) # constant
print(math.e) # constant

