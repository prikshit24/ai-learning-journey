# Exceptions example, try and except are ways of testing out user input before something goes wrong
# try:
#     x = int(input("Enter a number: "))
#     # print(x)
# except ValueError:
#     print("Invalid input, enter a number")
# else:
#     print(x)

# While loop and break example to get valid input
# while True:
#     try:
#         x = int(input("Enter a number: "))
#         # break
#     except ValueError:
#         print("Invalid input, enter a number")
#     else:
#         break 
# print(x)

# While loop and break with pass example to get valid input
# while True:
#     try:
#         x = int(input("Enter a number: "))
#         break
#     except ValueError:
#         pass

# Better way to get valid input using functions
def main():
    x = get_int("What's x? ")
    print(f"x is {x}")

def get_int(prompt):
    while True:
        try:
            return int(input(prompt))
        except ValueError:
            print("Invalid input, enter a number")

main()