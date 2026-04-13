name = input("enter the first name and last name of your friends separated by a comma:").split(", " )
list_1 = []
for names in name:
    parts = names.split()
    print(parts)
    first_name= parts[0]
    last_name= parts[1]
    first_initial = first_name[0]
    last_initial = last_name[0]

    abbreviation = first_initial + "," + last_initial + ","
    list_1.append(abbreviation)
print("abbreviation")
for x in list_1:
    print(x)






