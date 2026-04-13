class Massege:
    def __init__(self, sender, recever, the_massege, date):
        self.sender = sender
        self.recever = recever
        self.the_massege = the_massege
        self.date = date

user_one = Massege("ahmed", "ali", "hello how are you", "2026/04/15")
user_two = Massege("omar", "yahya", "where are you from","2026/1/10")
user_three = Massege("abdulfatah", "musab", "what are you doing now", "2026/2/12")

print(user_one.sender)
print(user_one.recever)
print(user_one.the_massege)
print(user_one.date)

print("--------------")

print(user_two.sender)
print(user_two.recever)
print(user_two.the_massege)
print(user_two.date)

print("--------------")

print(user_three.sender)
print(user_three.recever)
print(user_three.the_massege)
print(user_three.date)


