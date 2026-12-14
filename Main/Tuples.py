"""
-> tuples can be created with or without paranthesis()
-> Tuple items are ordered, unchangeable, and allow duplicate values.
"""

thisTuple = ("apple", "banana", "cherry", "banana")
# thisTuple3 = "apple", "banana", "cherry"
# print(len(thisTuple))

### tuple() constructor
tupleCons = tuple((1,2,3))
# print(tupleCons)

### you can update the touple by converting the tuple into a list, change the list, and convert the list back into a tuple
x = ("apple", "banana", "cherry")
y = list(x)
y[1] = "kiwi"
x = tuple(y)

print(x)

