import random
number= random.randint(1,50)

for i in range(5):
    guess= int(input("Enter a guess"))
    if number == guess:
        print("Well done, you guessed it right!")
        break
    else:
        print("Try again")