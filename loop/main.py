task = input("enter your tasks for today separated by a cooma:").split(", ")
done = []
not_done = []
for list in task:
    print(list)
    ask = input("did you finish?\n")
    if ask == "yes":
        print("nice job")
        done.append(list)
    else:
        print("try not to put it off")
        not_done.append(list)
    print("---------")
ask2 = input("do you want to see your today's progress? (yes or no)")
if ask2 == "yes":
    print(f" this is the tasks you done today {done} \n task you did not finish yet:{not_done}")
  
        
