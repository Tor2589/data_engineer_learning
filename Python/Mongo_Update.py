# Mongo_Update

import pymongo as pm

client = pm.MongoClient("mongodb://localhost:27017/")
mydb = client["pymdb"]
collection = mydb["mst_user"]

dataToReplace = {"username":"pedo1"}
newData = {"$set":{"username" : "Torpedo"}}

for x in collection.find():
    print("OLD DATA",x)

x = collection.update_one(dataToReplace,newData) #  In case of multiple match data upadate_one will update the first record
print(x.modified_count, "documents updated.")

for x in collection.find():
    print("NEW DATA",x)


#For Update multiple
#collection.update_many(dataToReplace,newData)
