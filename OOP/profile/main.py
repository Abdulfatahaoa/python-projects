class Profile:
    def __init__(self, name, email, langugue):
        self.name = name
        self.email = email
        self.langugue = langugue

user_1 = Profile("ahmed", "ahmed@gmail.com", "english")
user_2 = Profile("yayha", "yahya@gmail.com","arabic")
user_3 = Profile("musab", "musab@gmail.com", "somali")

print(user_1.name)
print(user_1.email)
print(user_1.langugue)
print("------------")

print(user_2.name)
print(user_2.email)
print(user_2.langugue)
print("---------------")

print(user_3.name)
print(user_3.email)
print(user_3.langugue)
