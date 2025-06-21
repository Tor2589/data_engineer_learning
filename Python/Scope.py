# Gobal - A global variable is defined outside all functions and can be accessed from anywhere in the file.

x = 10

def show():
    print(x)

show()
print(x)

# Local - A local variable is defined inside a function. It only lives inside that function.

def localscope():
    name = "Sagar"
    print("This is local scope",name)

# print(name) -> This will give error as name is not global variable hence we cannot call name outside function

# When local and global scope have same name
x = 10  #  In Global

def test():
    x = 20  # Local
    print(f"Inside variable x is {x}")

test()
print(f"Outside variable x is {x}")

# Global - Use global keyword when we want to modify a global variable from inside a function.

count = 0
print("printing couunt defined in global scope" ,count)
def changecount():
    global count                      # if we dont use global then python will give error If you assign (=) to a variable inside a function, Python treats it as a local variable — so we have to use global to say “No! I want to use the one outside!” But you can read without using global.
    count = count + 1
    print("printing count inside function",count)

changecount()
print("printing count ouside a function",count)

# Non Local -> used in nested function

def outer():
    x = 2589
    print("Outer",x)

    def inner():
        nonlocal x
        x += 1
        print("Inner",x)


    inner()
outer()





    
    


