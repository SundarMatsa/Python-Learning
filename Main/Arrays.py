"""
range() function:
    syntax:
    range(start, stop, step)
"""
import Modules as mx
import math

mx.greeting("Pavan")
# print(list(range(1, 10, 2)))

"""
# Iterators:
an iterator is an object that contains countable number of values.
__iter__() and __next__()

* Lists, tuples, dictionaries, and sets are all iterable objects
"""

### Built-in Math functions

# min() and max()

x = min(5, 10, 15)
y = max(5, 10, 15)
print(x, y)

# abs() - return absolute(positive) value of the specified value
p = abs(-7.25)
q = abs(7.25)
print(math.ceil(p), math.floor(q))

# pow(x, y) - returns the value of x to the power of y 
z = pow(4,3)
print(z)


### math module
# import math

a = math.sqrt(64)
print(a)

print(math.pi)


### User input
# print("Enter your name:")
name = input("Enter your name:")
print(f"Hello {name}")
