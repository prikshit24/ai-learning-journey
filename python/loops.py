i = 0

# while loop
# while i < 3:
#     print("hello")
#     i += 1

# repeat until
# while True:
    # n = int(input("What's n? "))
    # if n < 0:
    #     continue
    # else:
    #     break 
    # if n > 0:
    #     break

# for loop
# for _ in range(n):
#     print("hello")

# def main():
#     number = get_num()
#     hello(number)


# def get_num():
#     while True:
#         n = int(input("What's n? "))
#         if n > 0:
#             break
#     return n

# def hello(n):
#     for _ in range(n):
#         print("hello")
        
# main()

# students = ["Hermione", "Harry", "Ron", "Draco"]
# houses = ["Gryffindor", "Gryffindor", "Gryffindor", "Slytherin"]

# for student in students:
#     print(student)

# for i in range(len(students)):
#     print(i+1, students[i])

# dictionary iteration loop
# students = {
#     "Hermione": "Gryffindor", 
#     "Harry": "Gryffindor", 
#     "Ron": "Gryffindor", 
#     "Draco": "Slytherin"
#     }

# for s in students:
#     print(s, students[s], sep=" is in ")

# list of dictionary iteration loop
# students = [
#     {"name": "Hermione", "house": "Gryffindor"}, 
#     {"name": "Harry", "house": "Gryffindor"}, 
#     {"name": "Ron", "house": "Gryffindor"},
#     {"name": "Draco", "house": "Slytherin"}
# ]

# for s in students:
#     print(s["name"], s["house"], sep=" is in ")

# nested loops
def main():
    print_square(3)

def print_square(size):

    # for each row
    for i in range(size):

        # for each column
        for j in range(size):
            print("#", end="")

        # after printing all columns, move to the next row
        print()

main()