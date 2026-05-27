import random
playing = True
number = str(random.randint(0,9))
print("Guess the Secret Number from 1 to 9!")
while playing:
    guess = input("Enter your Guess : ")
    if number == guess:
        print("The Guess is correct!!")
        print("the secret number is",number)
        break
    else:
        print("Try Again")