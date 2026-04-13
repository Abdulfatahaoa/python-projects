import random
word = ["office", "octucode"]
random_word = random.choice(word)
display = ["_"] * len(random_word)


print("".join(display))
lives = 6
while "_"  in display and lives>0:
    guessed = input("enter a letter").lower()
    if guessed not in random_word:
        lives -=1
    for position in range(len(random_word)):
     if random_word[position] == guessed:
         display[position] = guessed
    print("".join(display))
    print(f"you have {lives}")

if lives == 0:
    print (""" 
***  you lose ***
+---+
  |   
  O   
 /|\  
 / \  
      
           """)
else:
    print(""" 
***   you win ***
          """)


         
