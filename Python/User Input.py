# User Input

name = input("Enter Your Name: ")
print("Entered name is :",name)

age = int(input("Enter number only:"))
print (f"Entered age is {age}")


try:
    age = int(input("Enter number only:"))
    print (f"in 5 years you will be {age+5}")
except ValueError:
    print("Enter numeric only")


try:
    num1 = int(input("Enter first number: " ))
    num2 = int( input("Enter second number: " ))
    result = num1 / num2
except ValueError:
    print("Enter numeric only")
except ZeroDivisionError:
    print("Cannot divide by Zero")
else:
    print(f"The Answer is {result}")
finally:
    print("Done")

def ageVerification():
    attempts = 0
    max_attempts = 2

    while attempts < max_attempts:
        try:
            age = int(input("Enter Your Age: "))
            if age< 18:
                raise ValueError("Age must be 18 or older")
            print("Age is Valid", age)
            
        except ValueError as e:
            print("Enter numeric only", e)
            attempts = attempts + 1
            print(f"Attempts left: {max_attempts - attempts}")
        else:
            print("DONE")
            break
    if attempts == max_attempts:
        print("No attempts left")




ageVerification()

    
