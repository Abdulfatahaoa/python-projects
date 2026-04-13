import random
number =int(input("enter a 4-digit pin code:"))
random_number = random.randint(1000,9999)
if len(str(number)) != 4:
    print('please write digit 4 number')
elif number==random_number:
    print("correct")
else:
    print(f"wrong, the correct number is {random_number}")
