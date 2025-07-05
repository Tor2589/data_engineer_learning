import json

with open("person.json", "r") as file:
    data = json.load(file)

print("Name:", data["name"])
print("Skills:", data["skills"])
