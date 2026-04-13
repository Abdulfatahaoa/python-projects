class User:
    def __init__(self,first_name,last_name,email,password,status="unactive"):
        self.first_name = first_name
        self.last_name = last_name
        self.email = email
        self.password = password
        self.status = status

def create_user():
    first_name = input("what is yourmfirst name")
    last_name = input("what is your last name")
    email = input("what is your email")
    password = input("what is your password")
    return User(first_name,last_name,email,password)

user1 = create_user()
print(f"your first name is {user1.first_name}, your last name is {user1.last_name}, your email is {user1.email} and your password is {user1.password} your status is {user1.status}")