print("hello to my world, get ready to the game")
game = input("choce one of this roads the right one or the left one\n").lower()
if game == "right":
    print("good choice now you will go to the next round")
    next_round = input("there is a question, what is the fastes animal:\n").lower()
    if next_round == "cheta":
        print("that's right next round")
        round_three = input("choce betwen apple or orang:\n").lower()
        if round_three == "apple":
            print("that is coorect, next round is the last round")
            last_round = input("who is the best player in the world:\n").lower()
            if last_round== "messi":
                print("congratltion you won the trophy")
            else:
                print("that is not a player")
        elif round_three== "orang":
            print("game over")
        else:
            print("invalid inswer")
    else:
        print("game over")
elif game == "left":
    print("game over")
else:
    print("the inswer invalid")
