import string
def encrypt(massege, shift):
    alphabet = string.ascii_lowercase
    
    encrypt_code = ""

    for letter in massege:
        if letter.lower() in alphabet:
            position = alphabet.index(letter.lower())
            new_position = (position - shift) % 26
            encrypt_letter = alphabet[new_position]
            if letter.isupper:
                encrypt_letter = encrypt_letter.upper()
            encrypt_code += encrypt_letter
        else:
            encrypt_code+=letter
    print(encrypt_code)

user_massege = input("enter a massege")
user_shift = int(input("enter a shift"))
encrypt(massege=user_massege,shift=user_shift)