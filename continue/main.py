# first import string and import alphabet
import string
alphabit = string.ascii_lowercase 

word = input("please enter a word")
encrypted_letter =""

# امسك حرف في الكلمه الاصليه
for letter in word:
    if letter in alphabit:
     position = alphabit.index(letter)
     new_position = (position + 2) % len(alphabit)
     encrypted_letter += alphabit[new_position]
    else:
       encrypted_letter += letter




print(f'{encrypted_letter}')