#Lambda function - lambda function can take any number of arguments, but can only have one expression.

x = lambda a : a + 10
print(x(10))

y = lambda a,b : a*b
print(y(10,20))

def myfunc(n):                #using lambda inside function - function definition that takes one argument, that argument will multiplied with unknown number
  return lambda a : a * n

mydoubler = myfunc(2)
mytripler = myfunc(3)

print(mydoubler(11))
print(mytripler(11))

