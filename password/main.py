import random
number = int(input("guess a number between 1 and 100"))
choice = random.randint(1,100)
while number!= choice:
    if number<choice:
        number = int(input("try again"))
