#sets
#in set duplicates are not allowed [1,True]/[0,False] are one value considered, Duplicate will be removed
newset = {"A","B","C",1,0,True,False}
print(newset)

set2 = set((1,2,23,4))
print(set2)
print(2 in set2)
print(2 not in set2)

set2.add(5)
print(set2)
set2.update(newset)
print(set2)

#add tuples, lists, dictionaries etc.
seta = {1,2,3,4}
setb = (5,6,7,8)
seta.update(setb)
print(seta)

setr = {1,32,4,5,6}
setr.remove(1) #will give error if value not exists
print(setr)
setr.pop() #remove random value
print(setr)

sett = {0,1,2,3,4,56,6}
x=sett.pop() #remove random value
print(x)
print(sett)

setr.discard(5) #will not give error if value not exists
print(setr)

sett.clear()
print(sett)
del(sett)

#join set
setA = {1,2,3,4}
setB = {"A","B","C","D"}
setC = setA.union(setB) #when using union need 3rd variable # when using update we not need 3rd variable union will remove duplicate
print(setC)

setD = {11,22,33,44}
setE = {"AA","BB","CC","DD"}
setX = {9,8,7,6}
setF = setD | setE #can use | instead of union but only for same datatype
print(setF)

setG = setE | setF | setX #multiple union
setG = setD.union(setE,setF,setX) #multiple union
print(setG)

new1 = {"sagar","gupta","new1"}
new2 = {"sagar","gupta","new2"}
new3 = new1.intersection(new2) # intersection will only keep duplicate value we can use & instead intersection
print(new3)
new4 = new1 & new2 # we can use & instead intersection but only for same datatype
print(new4)

inter1 = {1,2,3,4}
inter2 = {4,2,5,6}
inter1.intersection_update(inter2) # this will also keep duplicate but change original set we not need 3rd variable
print(inter1)

diff1 = {"A","B","C","D"}
diff2 = {"E","B","F","X"}
diff3 = diff1.difference(diff2)#items from first set that not present in other set, will not chagne the og set so 3rd variable required
print(diff3)
diff3 = diff1 - diff2 # can use - instead difference
print(diff3)
diff1.difference_update(diff2) # will change the og set so 3rd variable not required
print(diff1)

set1 = {"apple", "banana" , "cherry",1,1,3} # will remove duplicate and return result from both set, dont change og set so 3rd var req
set2 = {"google", "microsoft", "apple",2,2,3}
set3 = set1.symmetric_difference(set2) # can use ^ for symmetric_difference
print(set3)

set1 = {"apple", "banana" , "cherry",1,1,3} # will remove duplicate and return result from both set, change og set so 3rd var not req
set2 = {"google", "microsoft", "apple",2,2,3}
set1.symmetric_difference_update(set2)
print(set1)

