# A Python program that performs basic arithmetic operations.

# integer addition
x = int(input("Enter a number: "))
y = int(input("Enter a number: "))

print(x + y)

# float with rounding
a = float(input("Enter a number: "))
b = float(input("Enter a number: "))

c = round(a+b)

print(f"{c:,}")

# float division with 2 decimal rounding to the nearest integer
d = round (a/b)
print(d)

# float division with 10 decimal places
e = a/b
print(f"{e:,.10f}")
