import json

### convert python data into json
# json.dumps()

employee = {
    "name": "Sundar",
    "age": 25,
    "role": "QA Engineer",
    "skills": ["Python", "Playwright", "TypeScript"]
}

json_data = json.dumps(employee, indent=4)

print(json_data)
print(type(json_data))

### convert json into python dictionary - json.loads()

json_data = '{"name": "Sundar", "age": 25, "role": "QA Engineer"}'

python_data = json.loads(json_data)

print(python_data)
print(type(python_data))

# read json data from a file - json.load() 

with open("Resources/sample.json", "r") as file:
    employee_data = json.load(file)

print(employee_data)
print(employee_data["name"]) 

# write json data into a file - json.dump()
with open("Resources/employee.json", "w") as file:
    json.dump(employee, file, indent=4)
