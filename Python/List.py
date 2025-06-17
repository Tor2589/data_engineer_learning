#Python list

list1  = ["test1","test2","test3"]
print(list1) #define and print list
print (len(list1)) #ger length of list

my_string = "sagar"
my_list = list(my_string) #convert string to list
print(my_list)

my_tuple = ("a","b","c","aa",1)
my_list = list(my_tuple) #convert tuple to list
print (my_tuple)

my_set = {"a","b","c","aa",1}
my_list = list(my_set) #convert set to list
print (my_tuple)

my_list = range(9)
print(my_list) #print range in list

my_list = list(range(9)) #convert range to list
print(my_list)

list1  = ["test1","test2","test3"]
print(list1[1]) #print by index

list1  = ["test1","test2","test3"]
print(list1[1:2]) #print by index range

list2  = ["test1","test2","test3"]
list2[1] = "Sagar2" #change value of list by one index
print(list2)

list2  = ["test1","test2","test3"]
list2[1:2] = "Sagar2" #change value of list by splitting string
print(list2)

list2  = ["test1","test2","test3"]
list2[1:2] = ["Sagar2"] #change value of list without splitting string
print(list2)

list2  = ["test1","test2","test3","test4"]
list2[1:3] = ["Sagar2","sagar3"] #change mutiple value of list
print(list2)

new_list = [1,2,3,4]
new_list.insert(4,5) #insert value on list
print(new_list)
new_list.append("new") # append value in list
print(new_list)

old_list = [0,0,0,0]
new_list.extend(old_list) # extend or add two list together
print(new_list)
new_list.extend(["EX"]) # same as append
print(new_list)
new_list.extend("EX") # same as append but by slicing
print(new_list)

tuple1 = (1,2,3,4)
list1 = [4,5,6,7]
list1.extend(tuple1)  # extend tuple in list
print(list1);

list2 = ["A","b","c","D",1,2,3,4]
list2.remove("A") #Remove value  from list
print(list2)
list2.pop(2) #Remove value by index
print(list2)
del list2[0]
print(list2) #Delete by index
list2.clear() #clear the list
print(list2)
del list2     #delete whole list
#print(list2)

listloop = ["a","B","c","d","E"]
for x in listloop:
    print(x) # print each value the times iterated

listloop = ["a","B","c","d","E"]
[print(x) for x in listloop] # print each value the times iterated morden way
     

listloop = ["a","B","c","d","E"]
for x in listloop:
    print(listloop) # print whole list the times iterated

listloop = ["aa","Bb","cc","dd","Ee"]
for x in range(len(listloop)):
    print(listloop[x]) # print each value the times iterated

listloop = ["aa1","Bb2","cc3","dd4","Ee5"]
i = 0
while i < len(listloop):
    print(listloop[i]) # print each value the times iterated by while loop
    i = i+1

testlist = ["tse1","test2","test3","random"] #Comphernsion
newlist = []
for x in testlist:
    if "e" in x:
        newlist.append(x)
        print(newlist)
print(newlist)

testlist = ["tse1","test2","test3","random"]
newlist = [x for x in testlist if "e" in x]
print(newlist)   #Enchancement of code above

newlooplist = [x for x in range(10)]  # loop by range
print (newlooplist)

newlooplist = [x for x in range(10) if x < 5]  # loop by range with condition
print (newlooplist)

listloop = ["aa","Bb","cc","dd","Ee"]
newlist = [x.upper() for x in listloop] # convert to upper case using loop
print(newlist)

listsort = ["aa","Bb","cc","dd","Ee"]
listsort.sort() #sort list but wrong case format
print(listsort)

listsort = ["Zz","aa","Bb","cc","dd","Ee"]
listsort.sort(key= str.lower) #sort by case lower
print(listsort)

listsort = ["Zz","aa","Bb","cc","dd","Ee"]
listsort.sort(reverse=True) #reverse sort
print(listsort)

listsort = ["Zz","aa","Bb","cc","dd","Ee"]
listsort.sort(key= str.lower,reverse=True)
print(listsort) #reverse sort by converting lower

oldlist = ["p","q","j","c"]
newlist = oldlist.copy() # copy list from one to other
print(newlist)

oldlist = ["p","q","j","c"]
newlist = list(oldlist) #copy list by assing old to new one 
print(newlist)

oldlist = ["p","q","j","c"]
newlist = oldlist[:]  #copy list by assing old list all value using range :
print(newlist)

list1 = [1,2,3,4]
list2 = ['A','B','C']
list3 = list1+list2  # joining two list
print(list3)

list1 = [1,2,3,4]
list2 = ['A','B','C']
for x in list1:
    list2.append(x) #joining two list by appending using loop
print(list2)


           






