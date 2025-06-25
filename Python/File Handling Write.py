# File Handling Write

with open ("demo Write.txt","a+") as f1:
    f1.write("Added from IDE\n")
    f1.seek(0)
    print(f1.read())


# Write (append) to file (seperate read and write block)
with open("demo Write.txt", "a") as f1:
    f1.write("Added from IDE2\n")

# Read the file
with open("demo Write.txt", "r") as f1:
    print(f1.read())

# Override file

with open("demofile.txt", "w") as f:
  f.write("Woops! I have deleted the content!")
  
with open("demofile.txt") as f:
  print(f.read())


# Create and Remove a file
f2 = open ("NewDemoFile.txt" , "x")  # Create by adding X
import os
os.remove("NewDemoFile.txt")         # Remove by adding remove() method
#os.rmdir("foldername")              # Remove folder
