"""
A file containing a set of functions you want to include in your application.
"""

def greeting(name):
    print("Hello, " + name)

### datetime module
import datetime as dt

date = dt.datetime.now()
print(date)
print(date.year)
print(date.month)
print(date.strftime("%A")) #dateformatter - converts date or time into string format
# print(date.strptime("%A"))
print(dt.datetime.now().time())
print(dt.date.today())

# datetime.datetime(year, month, day, hour, minute, second)
mydate = dt.datetime(2024, 1, 1, 12, 30, 15)
print(mydate)