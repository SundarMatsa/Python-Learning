# x = 5
# y = "john"

# print(x)
# print(y)

## type casting

# a = str(3)
# b = int(3)
# c = float(3)
# print(a, b, c)

####
# x = "Python"
# y = "is"
# z = "awesome"
# print(x, y,z)
# print(x + y + z)

## global variables
x = "awesome"
def myfunc():
    ## local variable
    x = "fantastic"
    ## To create a global variable inside a function, you can use the global keyword.
    global z
    z = "amazing"
    print("python is " + x)
    print("Pyton is " + z)

myfunc()
print("python is " + x)
print("Pyton is " + z)