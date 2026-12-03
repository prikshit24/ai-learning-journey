# A Python program that performs basic arithmetic operations.

# integer addition
# x = int(input("Enter a number: "))
# y = int(input("Enter a number: "))

# print(x + y)

# float with rounding
# a = float(input("Enter a number: "))
# b = float(input("Enter a number: "))

# c = round(a+b)

# print(f"{c:,}")

# float division with 2 decimal rounding to the nearest integer
# d = round (a/b)
# print(d)

# float division with 10 decimal places
# e = a/b
# print(f"{e:,.10f}")

# function to calculate square and inbuilt python function pow(p,2) or ** operator
def main():
    p = int(input("Enter value for p: "))
    print("p square is", square(p))

def square(p):
    return p*p
    # return p**3
    # return pow(p, 4)

main()

# def main():
#     dollars = dollars_to_float(input("How much was the meal? "))
#     percent = percent_to_float(input("What percentage would you like to tip? "))
#     tip = dollars * percent
#     print(f"Leave ${tip:.2f}")


# def dollars_to_float(d):
#     return float(d.replace("$", "")) 

# def percent_to_float(p):
#     return float(p.replace("%", "")) / 100

# main()