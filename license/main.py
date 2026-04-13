age = int(input("how old are you: \n"))
licens = input("do you have license? \n")
if age >= 18 and licens.lower()=='yes':
    print("you can drive")
elif age < 18 or licens.lower()=="no":
    print("sorry, you can't drive")
else:
    print(f"sorry your {licens} was not understood")




