import random
print("welcome to 'whose wallet?' ")
print("you will give me a list of names, and I will pick a person to pay.")
pay = input("If you are ready, enter the names separated by a comma ")
name = pay.split(", ")
length = len(name)-1
random_number = random.randint(0,length)
random_person = name[random_number]
print(f"please ask {random_person} to take his wallet out, dinner is on him.")
