import pymongo as pm

client = pm.MongoClient("mongodb://localhost:27017/")

print(client.list_database_names())

db = client["pymdb"]

print(db.list_collection_names())

collection = db["mst_user"]

#Find one
x = collection.find_one()
print(x)

#Find all
for y in collection.find():
    print(y)

#Find all and return selected field
for z in collection.find({},{"_id":0,"username":1}): #1 will return  and 0 will not we can mention all with 1 and 0 or only printable we can mention
    print(z)

#Find with specified query
myquery = {"username":"sagar"}
    
for a in collection.find(myquery): 
    print(a)

for b in collection.find(myquery,{"username":1}):
    print(b)

a1 = collection.find().sort("username")
print("sorting",a1) # Return a list of iterable so we have to print it in look
for x1 in a1:
    print("sorted",x1)

'''
Limit the Result
To limit the result in MongoDB, we use the limit() method.
The limit() method takes one parameter, a number defining how many documents to return.
'''

testlimit = collection.find().limit(2)
for x in testlimit:
  print("printing with limit",x)


































