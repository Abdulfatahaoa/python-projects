print("""\n *** welcome to ishope calcllator *** """)
item = int(input("how many item are there in your basket today?"))
itam = []
price = []
for itemes in range(1,item +1):
    print("let's get to counting them...")
    ask = input(f"please tell me the name of item {itemes}")
    itam.append(ask)
    ask2 = float(input(f"what is the price of {ask} "))
    price.append(ask2)
ask_to_see=input("would you like to see your entire basket items?")
if ask_to_see == "yes":
    print(itam)
    ask3= input("would you like to see how much it'll cost?")
    if ask3 == "yes":
        print(sum(price))
    else:
        price("nice to see you")
else:
    print("nice to see you")