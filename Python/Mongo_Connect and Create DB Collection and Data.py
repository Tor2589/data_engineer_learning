#MongoDB_Connect and Create Database
'''
In MongoDB, a database is not created until it gets content!
'''
import pymongo as pm

client = pm.MongoClient("mongodb://localhost:27017/")   # Connect to DB
print(client.list_database_names())                     # List Databases

db = client["pymdb"]                                    # Create or connect to DB
collection = db["mst_user"]                             # Create or connect to collection

print(db.list_collection_names())                       # List Collections

mydata1 = {"username":"sagar","age":24,"role":"Super Admin","dept":"IT"}    #Data to be inserted
x = collection.insert_one(mydata1)                      # Inserting data
print(x.inserted_id)                                    # Print inserted data id

mydata2 = [{"username":"tor","age":21,"role":"Admin","dept":"IT"},
           {"username":"pedo","age":22,"role":"Credit","dept":"Infra"},
           {"username":"the game changer","age":23,"role":"Sales","dept":"Sales"}]    #Multiple Data to be inserted
y = collection.insert_many(mydata2)
print(y.inserted_ids)  # It is  inserting with mongo generated id

# To pass our own ID we can use _id keyword

mydata3 = [{"_id":1,"username":"tor","age":21,"role":"Admin","dept":"IT"},
           {"_id":2,"username":"pedo","age":22,"role":"Credit","dept":"Infra"},
           {"_id":3,"username":"the game changer","age":23,"role":"Sales","dept":"Sales"}]    #Multiple Data to be inserted
z = collection.insert_many(mydata3)
print(z.inserted_ids)  # It is  inserting with mongo generated id
