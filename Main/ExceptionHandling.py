"""
The try block lets you test a block of code for errors.

The except(catch in java) block lets you handle the error.

The else block lets you execute code when there is no error.

The finally block lets you execute code, regardless of the result of the try- and except blocks.
"""

try:
    # print(x)
    print("Hello")
except:
    print("An exception occured")
else:
    print("Nothing went wrong")
finally:
    print("the 'try except' is finished") 

# To throw (or raise) an exception, use the raise keyword.
x = -1

if x < 0:
    raise Exception("Sorry, no numbers below zero")
