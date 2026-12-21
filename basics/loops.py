import random

print("Welcome to guess the number!", end="")
input()
print("The rules are simple", end="")
input()
print("I will think of a number", end="")
input()
print("& you will try to guess it")
input()

number = random.randint(1,10)
isRight = False

while isRight != True:
    guess = input("Guess a number between 1 to 10: ")
    if int(guess) == number:
        print("You guessed {}. That's correct! you win".format(guess))
        isRight = True
    else:
        print("You guessed {}. That's wrong! try again".format(guess))


