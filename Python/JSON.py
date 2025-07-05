# JSON -> Javascript object notation
# JSON looks like python dictionary

#| Action                 | Function       | Python Type          | JSON Type            |
#| ---------------------- | -------------- | -------------------- | -------------------- |
#| Python → JSON (string) | `json.dumps()` | `dict`, `list`, etc. | `str`                |
#| JSON (string) → Python | `json.loads()` | `str`                | `dict`, `list`, etc. |
#| Save JSON to a file    | `json.dump()`  | —                    | Writes to file       |
#| Load JSON from a file  | `json.load()`  | —                    | Reads from file      |

import json

data = {
    "name"   : "sagar",
    "age"    : 24,
    "Carrer" : "Data Engigneer",
    "Is Now" : False
    }

json_string = json.dumps(data)  #convert python dictionay to json data
print(json_string)
#print(json_string[name]) will get error as it is json not python dictonary


data2 = '{"name": "Sagar", "age": 26, "employed": true}'
python_dict = json.loads(data2) # convert json to python dictionary
print(python_dict)
print(python_dict["name"])


x = {
  "name": "John",
  "age": 30,
  "married": True,
  "divorced": False,
  "children": ("Ann","Billy"),
  "pets": None,
  "cars": [
    {"model": "BMW 230", "mpg": 27.5},
    {"model": "Ford Edge", "mpg": 24.1}
  ]
}

print(json.dumps(x))
print(json.dumps(x, indent=4))
print(json.dumps(x, indent=4, separators=(". ", " = ")))
print(json.dumps(x, indent=4, sort_keys=True))

