class counter:
    def __init__(self,number):
        self.number = number

    def __iter__(self):
        return self

    def __next__(self):
        self.number = self.number + 1
        return self.number

c1 = counter(1)
print (next(c1))
print (next(c1))
print (next(c1))
print (next(c1))
print (next(c1))                      # writing each time next to avoid this refer below code



class counter:
    def __init__(self,number):
        self.number = number

    def __iter__(self):
        return self

    def __next__(self):
        if self.number < 10:
            self.number = self.number + 1
            return self.number
        else:
            raise StopIteration

for x in counter(1):                  # it is starting from 2 to start it from one refer below code
    print(x)




class counter:                       # now it will start from 1
    def __init__(self,number):
        self.number = number

    def __iter__(self):
        return self

    def __next__(self):
        if self.number <= 10:
            current = self.number
            self.number = self.number + 1
            return current
        else:
            raise StopIteration

for x in counter(1):                 
    print(x)



class counter:                     #another way of writing loop in iterator
    def __init__(self,number):
        self.number = number

    def __iter__(self):
        return self

    def __next__(self):
            self.number = self.number + 1
            return self.number

for x in counter(1):
    print(x)
    if x > 5:
        break

        
