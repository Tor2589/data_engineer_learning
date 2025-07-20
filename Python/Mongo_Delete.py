# Mongo_Delete

import pymongo as pm

client = pm.MongoClient("mongodb://localhost:27017/")
mydb = client["pymdb"]
collection = mydb["mst_user"]

dataToDelete = {"username":"the game changer1"}

x = collection.delete_one(dataToDelete) # By defualt delete_one will delete first record in case of multiple match
print(x.deleted_count, "documents deleted.")


# To delete many record
#collection.delete_many(dataToDelete)

# To delete all records
#collection.delete_many({})

# To drop a collection
#collection.drop()
