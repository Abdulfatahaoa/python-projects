is_egyption = input("are you egyption? type 'yes' or 'no'\n").lower()
if is_egyption== 'yes':
    print("good that's the first step") 
    is_18 = input("are you older ther 18 :\n").lower()
    if is_18 == 'yes':
      print("you can have an ID")
    else:
       print("sorry you can't have it")
       print("please back when you turn 18")
else:
   print("sorry you are not egyption")
    
