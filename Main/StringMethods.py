## Strings

## multiline strings
text = """ Lorem ipsum dolor sit amet,
consectetur adipiscing elit,
sed do eiusmod tempor incididunt
ut labore et dolore magna aliqua. """
# print(text)

p = "Hello, World"
# print(p[1])

# for q in p:
#     print(q)

## String length:
# print(len(p))

## check string
# txt = "The best things in life are free!"
# print("free" in txt)

# if "free" in txt:
#     print("yes")


## Check if NOT
# print("exp" not in txt)

# ## slicing
# print(txt[3:10])
# ## slice from start
# print(txt[:12])
# ## slice from end
# print(txt[5:])
# ##negative indexing
# print(txt[-5:-2])

# word = " PythOn "

# ## Uppercase
# print(word.upper())
# ## Lowercase
# print(word.lower())
# ## remove whitespace
# print(word.strip())
# ##string replace
# print(word.replace("h", "j"))

# print(txt.split(" "))

### STRING FORMAT
### we can combine string and number by using format() method or f-strings.
### f-strings
# age = 36
# print(f"my age is {age}")

price = 153
### decimal by using place holder and you can do math also
# print(f"the price is {price:.2f} dollars")
# print(f"the price is {20 * 30} dollars")

### capitalize() - converts the firat characte to upper
word = "python"
print(word.capitalize())



