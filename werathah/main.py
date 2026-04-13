print("Your Father left you an inheritance, on the condition that you answer three question\n if you answer them all correctlly, you receive the inheritance, if you grt even one wrong you lose it.")
first_question = input("what was your father fevoret color? red or blue:\n").lower()
if first_question == "blue":
    print("you get to the next round")
    second_question = input("what was your father fev desh? pasta or rice?\n").lower()
    if second_question== "pasta":
        print("nice!next round")
        last_question = input("what was your father name? ahmed or ali?\n").lower()
        if last_question == "ahmed":
            print("congratiltion! you won the treasure")
        elif last_question== "ali":
            print("get out !")
        else:
            print("invalid answer")
    elif second_question== "rice":
        print("oops! wrong answer")
    else:
        print("invalid answer")
elif first_question=="red":
    print("wrong answer game over")
else:
    print("invalid choice")
        