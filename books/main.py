# اولا اكتب الكتب التي تمتلكها 
library = []
books = input("enter the books you own:")
library.append(books)
books_1 = input("add anthoer book you own( or press enter to skip:)")
if books_1:
    library.append(books_1)
print(f"you library book are {library}")

#ثانيا اكتب الكتب التي تتمناها 
wishlist =[]
wish = input("enter your wishlist books:")
wishlist.append(wish)
wish_1 = input("enter another wishlist book (or press enter to skip:)")
if wish_1:
    wishlist.append(wish_1)
    print(f"your wishlist books are {wishlist}")

#ثالثا استخرج كتاب من كتب امنياتك تمتلكه حاليا

own = input("enter a book on your wishlist you owned (or press enter to skip:)")
if own and wishlist :
    library.append(own)
    wishlist.remove(own)
    print(f"update you library {library}")
    print(f"update your wishlist {wishlist}")

# كتب ستتبرع بها من مكتبتك

donate = input("enter a book you want to donated (or press enter to skip:)")
if donate and library:
    library.remove(donate)
    print(f"your final library books are: {library}")
    print(f"your final wishlist are: {wishlist}")
