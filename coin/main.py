import random
print('welcome to the coin Guessing Game!\n Choose a method to toss the coin:')
print("1.Using random.randint()\n2.Using random.random()")
choice = input("enter your choice ( 1 or 2 ):")
if choice == "1":
    random_number = random.randint(0,1)
    if random_number == 0:
        computer_result = "heads"
    else:
        computer_result= "tails"
elif choice == "2":
    if random.random() >=0.5:
        computer_result = "heads"
    else:
        computer_result= "tails"
else:
    print("invalid choice")

user_choice = input("enter your guess (heads or tails):")
if user_choice.lower()==computer_result.lower():
    print("congrats you win")
else:
    print("sorry you loss")


print(f"the computer choice {computer_result}")











