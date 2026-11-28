# Veriable and Concatenation :- 
name = input("What's your name? ")

# These functions are used to perform operations on string and can be used together

# Remove leading/trailing spaces from string
# name = name.strip()

# Capitalize() -> Convert first character of string to uppercase
# name = name.capitalize()

# title() -> Convert first character of each word in string to uppercase
# name = name.title()

# split() -> Split string into list of strings based on the character passed as argument
first, last = name.split(" ")

print("Hello " + name + "!")

#another way to pass multiple arguments to print function
print("Hello",name)

# Keep seprate print in same line by using end="", bydefault value of end is "\n"
print("Hello ", end="")
print(name + "!")

# Bydefault value of sep is " ", it contains space, we can change it, we are using "," for separator.
print("Hello", name, sep="->")

# F-string (Formated string literal)
print(f"Hello, {name}")

print(first)