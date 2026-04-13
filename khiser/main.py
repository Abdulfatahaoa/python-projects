import string
alphbet = string.ascii_lowercase
alphbet_upper = string.ascii_uppercase
massege = input("enter a massege")
shift_number = int(input("Enter a shift number"))

encrypted_code = ""
encrypted_number = ""
def ask(massege, shift):
    print(f"{massege}, {shift}")

for letter in massege:
    if letter in alphbet:
        position = alphbet.index(letter)
        new_position = (position + shift_number) % len(alphbet)
        encrypted_code += alphbet[new_position]
    elif letter in alphbet_upper:
        position = alphbet_upper.index(letter)
        new_position = (position + shift_number) % len(alphbet_upper)
        encrypted_code += alphbet_upper[new_position]
    else:
        encrypted_code += letter

print(encrypted_code)




