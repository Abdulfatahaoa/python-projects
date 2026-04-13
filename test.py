seconds = int(input("enter the duration in seconds:\n"))
hours = seconds//3600
minutes = (seconds % 3600)//60
int_seconds = minutes%seconds
print(f"the duration is: {hours} hours and {minutes} minutes and {int_seconds} seconds")