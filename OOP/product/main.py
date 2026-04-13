class Product:
    def __init__(self, name, price, detels, rate):
        self.name = name
        self.price = price
        self.detels = detels
        self.rate = rate

Product1 = Product("apple", 20, "it is a fruit",4.8)
Product2 = Product("orange", 30, "fruit", 4.1 )
Product3 = Product("phone", 1000, "apple device", 4.4)

print(Product1.name)
print(Product2.detels)
print(Product3.rate)

