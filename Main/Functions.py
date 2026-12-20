def my_function():
    # print("Hello world")
    return "Hello World"

print(my_function())  

def my_name(fname): # parameter
    print(fname + " matsa")

my_name("sundar")   #argument

### default parameter values:

def default_param(name = "sundar"):
    print("Hello", name)

default_param("sai")
default_param("")
default_param()

### keyword arguments/kwargs

def keyword_args(animal, name):
    print("I have a", animal)
    print("My", animal + "'s name is", name)

keyword_args(animal = "dog", name = "Buddy")

### arbitrary arguments - *args

def arbitary_args(*child):
    print("the youngest child was", child[0])
    print("the youngest child was", child)

arbitary_args("jay", "vardhan", "jaydev")   

### arbitary keyword arguments - **kwargs
"""
You can use both *args and **kwargs in the same function.
The order must be:
    regular parameters
    *args
    **kwargs
"""

def arbitary_Keyword_args(**name):
    print("last name is", name["fname"])
    print("last name is", name["lname"])
    print("last name is", name)

arbitary_Keyword_args(fname = "jay", lname="matsa")

### unpacking lists with *
def my_function1(a, b, c):
  return a + b + c

# numbers = [1, 2, 3]
# result = my_function1(*numbers) # Same as: my_function(1, 2, 3)
# print(result)

### unpacking dictionaries with **

def my_function2(fname, lname):
  print("Hello", fname, lname)

person = {"fname": "Emil", "lname": "Refsnes"}
my_function2(**person) # Same as: my_function(fname="Emil", lname="Refsnes")


### Decorator:
# @decorator_name
def changecase(func):
    def inner():
        return func().upper()
    return inner

@changecase
def myfunction3():
    return "Hello sundar"

print(myfunction3())

### lambda functions:

def multiplier(n):
    return lambda a : a + n

addfunc = multiplier(10)

print(addfunc(20))

### Lambda with built-in functions:
### map(), filter() and sorted()
## 1. map():
numbers = [1, 2, 3, 4, 5]

def double(x):
    return x * 2

doubled = list(map(double, numbers))
print(doubled)

result = list(map(lambda x : x*2, numbers))
print(result)

even = list(map(lambda x : x%2, numbers))
print(even)

## 2. filter():

odd = list(filter(lambda x : x % 2 != 0, numbers))
print(odd)

## 3. sorted():
unsorted = [9,3,1,6,4,0,11]
sortednum = list(sorted(unsorted, key=None, reverse=True))
print(sortednum)

### recursion:
def recursionfunc(n):
    if n<=0:
        print("close!!!")
    else:    
        print(n)
        recursionfunc(n-1)

recursionfunc(5)      

### fibonacci series:
### 0,1,1,2,3,5,8,13,......

def fibonacci(n):
    if n<=1:
        return n
    else:
        return fibonacci(n-1) + fibonacci(n-2)

print(fibonacci(7))

### Generators - are functions that can pause and resume their execution.


