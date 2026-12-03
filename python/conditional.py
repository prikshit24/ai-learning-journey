# conditional statements and oprations
# x = int(input("Enter value of x: "))
# y = int(input("Enter value of y: "))

# if else if statements
# if x < y:
#     print("x is less than y")
# elif x > y:
#     print("x is greater than y")
# else:
#     print("x is equal to y")

# or 
# if x < y or x > y:
#     print("x is not equal to y")
# else:
#     print("x is equal to y")

# not equal to operator
# if x != y:
#     print("x is not equal to y")
# else:
#     print("x is equal to y")
    
# nested if else statements
# if x < y:
#     if x < 0:
#         print("x is negative")
#     else:
#         print("x is positive")
# else:
#     if y < 0:
#         print("y is negative")
#     else:
#         print("y is positive")

# find the grade based on the score
# score = int(input("Enter the score:"))

# using and operator
# if score >= 90 and score <= 100:
#     print("A")
# elif score >= 80 and score < 90:
#     print("B")
# elif score >= 70 and score < 80:
#     print("C")
# elif score >= 60 and score < 70:
#     print("D")
# else:
#     print("F")

# chained comparison
# if  90 <= score <= 100:
#     print("A")
# elif 80 <= score < 90:
#     print("B")
# elif 70 <= score < 80:
#     print("C")
# elif 60 <= score < 70:
#     print("D")
# else:
#     print("F")

# find the discount
# age = int(input("Enter your age:"))

# if age >= 18 and age <= 60:
#     print("You are eligible for a discount")
# else:
#     print("You are not eligible for a discount")

# check if a number is even or odd
# def main():
#     x = int(input("Enter a number: "))
#     if is_even(x):
#         print("Even")
#     else:
#         print("Odd")

# def is_even(x):
#     return True if x % 2 == 0 else False

# main()

# match case statement
name = input("What's your name? ").capitalize()

match name:
    case "Harry" | "Ron" | "Hermione":
        print("Gryffindor")
    case "Draco":
        print("Slytherin")
    case "Luna":
        print("Ravenclaw")
    case "Cedric":
        print("Hufflepuff")
    case _:
        print("Unknown")

# In a file called interpreter.py, implement a program that prompts the user for an arithmetic expression and then calculates and outputs the result as a floating-point value formatted to one decimal place. Assume that the user’s input will be formatted as x y z, with one space between x and y and one space between y and z, wherein:

# x is an integer
# y is +, -, *, or /
# z is an integer
# For instance, if the user inputs 1 + 1, your program should output 2.0. Assume that, if y is /, then z will not be 0.

# Note that, just as python itself is an interpreter for Python, so will your interpreter.py be an interpreter for math!

# example

# Expression: 1 + 1
# 2.0                                                                             
# Expression: 4 / 3
# 1.3                                                                             
# Expression: 100 - 1
# 99.0                                                                            
# Expression: -1 + 100
# 99.0

expression = input("Expression: ").strip()
x, y, z = expression.split()
x = float(x)
z = float(z)

match y:
    case "+":
        result = x + z
    case "-":
        result = x - z
    case "*":
        result = x * z
    case "/":
        result = x / z
    case _:
        result = None

if result is None:
    print("Unknown operator")
else:
    print(f"{result:.1f}")


