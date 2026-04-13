













color = []
first = input("add the first colocr you like:")
color.append(first)
ask = input("do you like to add another color (yes or no)")
if ask == "yes":
    second = input("choose another color:")
    color.append(second)
    print("the colors you like is:")
    print(color)
elif ask== "no":
     print("the color you like is")
     print(color)
else:
     print("invalid answer")