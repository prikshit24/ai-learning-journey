# How to import a library and use its functions 

# import random
# from random import choice, randint
# import statistics 
import sys
# import cowsay
import requests
import json

# # How to use a function from a library (need to use the library name before the function name)
# coin = random.choice(["heads", "tails"])
# print(coin)

# # How to use a function from a library and not use the library name before the function name
# number = random.randint(1, 10)
# print(number)

# # Shuffling a list in place (modifies the original list)
# cards = ['jack', 'king', 'queen']
# random.shuffle(cards)
# for card in cards:
#     print(card)

# # Using the mean function from the statistics library
# print(statistics.mean([100, 90]))

# # Checking length of arguments
# if len(sys.argv) < 2:
#     print("Too few arguments")
# elif len(sys.argv) > 2:
#     print("Too many arguments")
# else:
#     print("hellon my name is", sys.argv[1])

# # exiting the program with an error message
# if len(sys.argv) < 2:
#     sys.exit("Too few arguments")
# elif len(sys.argv) > 2:
#     sys.exit("Too many arguments")
# print("hellon my name is", sys.argv[1])

# # Slicing a list
# for arg in sys.argv[1:]:
#     print(arg)

# # Using the cowsay library to print a message in a cow's mouth
# if len(sys.argv) == 2:
#     cowsay.cow("hello, " + sys.argv[1])

# # using the requests library to get data from the internet and the json library to parse it
# if len(sys.argv) != 2:
#     sys.exit()

# # fetch api data
# response = requests.get("https://itunes.apple.com/search?entity=song&limit=50&term=" + sys.argv[1])
# print(json.dumps(response.json(), indent=2))

# # parse api data
# o = response.json()
# for result in o["results"]:
#     print(result["trackName"])

