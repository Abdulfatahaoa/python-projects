import os
import time
def clear_screen():
    os.system('cls' if os.name == 'nt' else 'clear')

class User:
    def __init__(self, first_name, last_name, email, password, status="unactive"):
        self.first_name = first_name
        self.last_name = last_name
        self.email = email
        self.password = password
        self.status = status
    
    def display_user(self):
        print(f"first name {self.first_name}")
        print(f"last name {self.last_name}")
        print(f"email {self.email}")
        print(f"status {self.status}")
        print('_' * 20)
        
def creat_user():
    first_name = input("enter your first name")
    last_name = input("enter your last name")
    email = input("enter your email")
    password = input("enter your password")
    return User(first_name,last_name,email,password)

new_user = []
while True:
    print("\n welcome to user mangment \n")
    print("\n choose an action\n")
    print("1. add a new user")
    print("2. display all users")
    print("3. Exit\n")

    chocie = input("enter your choice:")
    

    if chocie == "1":
        new_user.append(creat_user())
        print("user added successfully!")
        time.sleep(2)

    elif chocie == "2":
        clear_screen()

        if new_user:
            print("displaying all new users.....")
            time.sleep(2)
            for i in new_user:
                i.display_user()
                time.sleep(2)
        else:
            print("sorry, didn't find any users")
            time.sleep(2)
    elif chocie == "3":
        print("Exiting....")
        break
    else:
        print("invalid choice please try again")
        time.sleep(2)





    
            





