# Calling created modules

#import Modules as m
#Modules.add(1,2)
#Modules.greet("Sagar")


#import Modules as m

#m.add(1,2)
#m.greet("Sagar")
    

from Modules import greet as g , add as a
a(1,2)
g("Sagar")

#When imported module have print or function call in the file then it will in when we do import <filename>
#Python loads and executes the entire Modules.py file from top to bottom — just like it's running it directly.
#So any print statements, function calls, loops etc. at the top level will run immediately.
#To Prevent That we can use " if __name__ == "__main__": " in the main file which we are importing
#Go to modules file to check the implementation
