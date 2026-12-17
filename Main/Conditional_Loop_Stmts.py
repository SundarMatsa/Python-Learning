### if-elif-else chain

score = 35

if score >= 90 and score <= 100:
    print("Grade A")
elif score >= 80 and score < 90:
    print("Grade B")
elif score >= 70 and score < 80:
    print("Grade c")
elif score  >= 35 and score < 70:
    print("Grade D")
elif score < 35 and score >= 0:
    print("Fail")
else:
    print("Enter valid score")    

### short hand if
a = 5
b = 2

# if a > b: print("a")

### short hand if ... else
# print("A") if a > b else print("B")

"""
Logical operators are used to combine conditional statements. Python has three logical operators:

and - Returns True if both statements are true
or - Returns True if one of the statements is true
not - Reverses the result, returns False if the result is true
"""

age = 25
# is_student = False
# has_discount_code = True

# if (age < 18 or age > 65) and not is_student or has_discount_code:
#   print("Discount applies!")

### pass statement
if a > b:
    pass

### match statement - like swith statement in java
### '_' - default

match 4:
        case 1:
            print("Sunday")

        case 2:
            print("monday")
        case 3:
            print("Tuesday")
        case 4:
            print("Wednesday")
        case 5:
            print("Thursday")
        case 6:
            print("Friday")
        case 7:
            print("Saturday")
        case _:
            print("enter valid  number")   

"""
Looping statements
* for loop
* while loop
""" 

#### while with else:

i = 1

while i < 6:
    print(i)
    if i == 3:
        break
    i += 1  

else:
    print(i)

### range()
# range(start, stop, increment)    


