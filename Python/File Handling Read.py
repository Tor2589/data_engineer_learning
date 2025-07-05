# File Handling
'''
"r" - Read - Default value. Opens a file for reading, error if the file does not exist

"r+ " - Read and write - Default value. Opens a file for reading, error if the file does not exist

"a" - Append - Opens a file for appending, creates the file if it does not exist

"a+" - Append & Read - Opens a file for appending and use to be read directly no need to create seperate block

"w" - Write - Opens a file for writing, creates the file if it does not exist

"x" - Create - Creates the specified file, returns an error if the file exists

"t" - Text - Default value. Text mode

"b" - Binary - Binary mode (e.g. images)'''

file = open("demo.txt")
file = open("demo.txt", "rt")     #other way of writing above code
print(file.read())                # To read the file
file.close()
#print(file.read())                # This will give error as file is already closed          

with open("demo.txt") as f1:
    print(f1.read())        # To read characters of file. First 3 characters will be printed | By adding two read together only first will run to overcome this we need to add seek()
    f1.seek(0)              # Reset pointer/cursor to 0 
    print(f1.read(3))
    print(f1.tell())       # It will display the pointer location
    f1.seek(0)                
    print(f1.readline())     # To get line of file to get 3 lines we have to write this print statement 3 times
    f1.seek(0)
    print(f1.readline())
    f1.seek(0)

f = open("demo.txt", "r")
for line in f:
    print("File Handling ", line.strip())  # strip() removes newline character
f.close()


