
myList = ["pavan", "sai", "jagadee", "ravi", "sai", "narendra", "sai"]
# print(myList)

"""
List items are ordered, changeable and allows duplicates
List items can be any datatype and contain different datatype.
"""
### len()
# print(len(myList))

# print(type(myList))

### list constructor
thisList = list(("iuy8", 12, True))
# print(thisList)

# print(myList[1])
# print(myList[2:5]) ## range - returns new list

#print("sai" in myList) ### check if item exist

myList[5] = "sekhar"
#print(myList)

myList.insert(6, "mani")
#print(myList)

thisList.append("ujnbijh")
#print(thisList)

thisList.extend(myList) ### to append from another list to current list
#print(thisList)
#print(myList)

myList.remove("sekhar")
#print(myList)

myList.pop(3) ### removes at specified index, if you not specify the index it will removes last element
#print(myList)

del myList[3]
#print(myList)

thisList.clear() ### clears the items in the list, list remains empty
#print(thisList)

# for i in myList:
#     print(i)

# for i in range(len(myList)):
#     print(myList[i])


fruits = ["orange", "mango", "kiwi", "pineapple", "banana"]
# newList = []
# for x in fruits:
#     if "a" in x:
#         newList.append(x)

### list comprehension:
newList = [x for x in fruits if "a" in x]

# print(newList) 

## sorts ascending order
# fruits.sort()
## sorts descending order 
# fruits.sort(reverse=True)

# ##Reverse the order
# fruits.reverse()

# print(fruits) 

### copying the list - 3 ways
### 1. copy()method
# myList = fruits.copy()
### 2. list() method
# myList = list(fruits)
### 3. slice operator
# myList = fruits[:]

# print(fruits)
# print(myList)

### join lists

list1 = ["a", "b", "c"]
list2 = [1, 2, 3]

list3 = list1 + list2
print(list3)




