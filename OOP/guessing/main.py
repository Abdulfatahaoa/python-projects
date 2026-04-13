import random

choice = random.randint(1,100)

while True:
    user_choice = int(input("Guess the number between 1 to 100"))
    if choice>user_choice:
        print("it is too low")
    elif choice<user_choice:
        print("too high")
    elif choice == user_choice:
        print("congrats")
        break
    else:
        print("invalide choice")