import random
import time
while True:
    choice = input("roll the dice (y/n): ").lower()
    if choice == "y":
        dice1 = random.randint(1,6)
        dice2 = random.randint(1,6)
        print(f" ({dice1},{dice2})")
    elif choice == "n":
        print("thank you for playing")
        break
    else:
        print("invalid choice")
        time.sleep(3)

        