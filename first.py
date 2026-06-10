import random

list=['t','e','g','s','a']
word=random.choice(list)

for i in range(1,6):
    userWord=input("guess the word=")
    if word == userWord :
        print("congratulation you are winner ")
        break
    else:
        print("your word is incorrect guess again :")
else:
    print("game over ! your 6 attenpt is done")

