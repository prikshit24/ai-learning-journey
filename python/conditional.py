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