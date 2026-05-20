import random
playing = True
number = random.randint(0,9)
while playing:    
    guess = int(input("Guess a number between 0 and 9: "))
    if guess == number:
        print("Congratulations! You guessed the number.")
        playing = False
    else:
        print("Wrong guess. Try again!")