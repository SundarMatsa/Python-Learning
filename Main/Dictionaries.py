"""
Dictionaries are used to store data values in key:value pairs.

A dictionary is a collection which is ordered*, changeable and do not allow duplicates.
Dictionaries are written with curly brackets, and have keys and values
Dictionaries cannot have two items with the same key
"""

thisDict = {
    "brand" : "Ford",
    "model" : "Mustang",
    "year" : 1964,
    "price" : 98765
}

# print(thisDict)
# print(len(thisDict))

### accessing the items
# print(thisDict["brand"])
# print(thisDict.get("model"))

### get keys
# print(thisDict.keys())

### add new items
thisDict["color"] = "black"

# print(thisDict)

### get values
# print(thisDict.values())

### get items
# print(thisDict.items())

### update
# thisDict.update({"year" : 2000})
# print(thisDict)

### remove dictionary items
## 1. pop()
# thisDict.pop("model")
## 2. popitem() - removes last item
# thisDict.popitem()
## 3. del - removes the item with the specified key and also deletes the dictionary completely
# del thisDict["model"]
# del thisDict
## 4. clear() - empties the dictionary
# thisDict.clear()
# print(thisDict)

### copy()
# myDict = thisDict.copy()
# myDict = dict(thisDict)

# print(myDict)

### nested dictionaries
myfamily = {
  "child1" : {
    "name" : "Emil",
    "year" : 2004
  },
  "child2" : {
    "name" : "Tobias",
    "year" : 2007
  },
  "child3" : {
    "name" : "Linus",
    "year" : 2011
  }
}