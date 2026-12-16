"""
A set is a collection which is unordered, unchangeable*, and unindexed.
**Set items are unchangeable, but you can remove items and add new items.
** do not allow duplicate values
*** True and 1 is considered the same value,
False and 0 is considered the same value
"""

thisSet = {"apple", "banana", "kiwi"}
# print(thisSet)
# print(len(thisSet))

# thisset = {"apple", "banana", "cherry", True, 1, 2}

# print(thisset)

# for x in thisSet:
#     print(x)

### ADD Items to set (add() method)
thisSet.add("papaya")
# print(thisSet)
tropical = {"pineapple", "mango", "papaya"}

### To add items from another set into the current set, use the update() method.
thisSet.update(tropical)
# print(thisSet)

### remove set items - remove() or discard() method
# thisSet.remove("mango") ## If the item to remove does not exist, remove() will raise an error.
# thisSet.remove("dragon")
# thisSet.discard("dragon")
# print(thisSet)

### pop() method will remove a random item
thisSet.pop()
# print(thisSet)

### clear() method empties the set.
# thisset = {"apple", "banana", "cherry"}

# thisset.clear()

# print(thisset)

### The del keyword will delete the set completely
# del thisset
# print(thisset)

# set1 = {"a", "b", "c"}
# set2 = {1, 2, 3}
# set3 = {"John", "Elena"}
# set4 = {"apple", "bananas", "cherry"}
# y = (1, 2, 3)

### Union() or '|' - returns a new set with all items from both sets
# set3 = set1.union(set2)
# mySet = set1 | set2
# mySet = set1.union(set2, set3, set4)
# mySet = set1 | set2 | set3 | set4

### join set with tuple
# z = set4.union(y)

# print(z)

### intersection() or '&' - return a new set, that only contains the items that are present in both sets.
set1 = {"apple", "banana", "cherry"}
set2 = {"google", "microsoft", "apple"}

# set3 = set1.intersection(set2)
# set3 = set1 & set2
# print(set3)

### difference() or '-' - return a new set that will contain only the items from the first set that are not present in the other set.
# set3 = set1.difference(set2)
# set3 = set1 - set2
# set3 = set2 - set1
# print(set3)

"""
frozenset is an immutable version of a set
Unlike sets, elements cannot be added or removed from a frozenset.
"""
x = frozenset({"apple", "banana", "cherry"})
print(x)
print(type(x))
