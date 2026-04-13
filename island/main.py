print(""" @@@@@                                        @@@@@
@@@@@@@                                      @@@@@@@
@@@@@@@           @@@@@@@@@@@@@@@            @@@@@@@
 @@@@@@@@       @@@@@@@@@@@@@@@@@@@        @@@@@@@@
     @@@@@     @@@@@@@@@@@@@@@@@@@@@     @@@@@
       @@@@@  @@@@@@@@@@@@@@@@@@@@@@@  @@@@@
         @@  @@@@@@@@@@@@@@@@@@@@@@@@@  @@
            @@@@@@@    @@@@@@    @@@@@@
            @@@@@@      @@@@      @@@@@
            @@@@@@      @@@@      @@@@@
             @@@@@@    @@@@@@    @@@@@
              @@@@@@@@@@@  @@@@@@@@@@
               @@@@@@@@@@  @@@@@@@@@
           @@   @@@@@@@@@@@@@@@@@   @@
           @@@@  @@@@ @ @ @ @ @@@@  @@@@
          @@@@@   @@@ @ @ @ @ @@@   @@@@@
        @@@@@      @@@@@@@@@@@@@      @@@@@
      @@@@          @@@@@@@@@@@          @@@@
   @@@@@              @@@@@@@              @@@@@
  @@@@@@@                                 @@@@@@@
   @@@@@                                   @@@@@
""")
door = input(" welcome to my island!\n There are two doors in front of you.🚪 a red door and a blue door 🚪 \n which door do you want to open?\n ").lower()
if door == "red":
    print("great! you now enter the room")
    room = input("you found there three boxes 🎁 white, 🎁 black,🎁 green\n which box do you want to open?\n ").lower()
    if room == "white": 
        print("oops! you opend a box filled with snaks 🐍🐍")
    elif room == "black":
        print("oops! you opend a box filled of spiders🕷🕷 ")
    elif room == "green":
        print("congratulations! you found the treasure!💰💰💰 ")
    else:
        print("invalid choice! 🤷🏻‍♀️")
elif door == "blue":
    print("oops! you chose the crocoddile door\n Game Over! 🐊🐊🐊")
else:
    print("Invalid choice!🤷🏻‍♀️🤷🏻‍♀️ ")
