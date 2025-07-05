import json

person = {
    "name": "Sagar",
    "age": 24,
    "employed": True,
    "skills": ["Python", "SQL"]
}

with open("person.json", "w") as file:
    json.dump(person, file, indent=4, sort_keys=True)

print(" JSON data saved to file.")
