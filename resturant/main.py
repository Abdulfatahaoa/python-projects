menu = input("hello welcome to our resturant what would like to order, we have meat,checken,fish\n")
if menu.lower()=="fish" or menu.lower()== "meat" or menu.lower() == "checken":
    print(f"{menu} nice choice")
else:
    print(f"sorry we don't have that {menu}")
