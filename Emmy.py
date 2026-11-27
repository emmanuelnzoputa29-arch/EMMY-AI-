import random

print("Hello! I am EMMY AI - Version 0.4")
print("My creator is Emmysaint")
print("Let's play a GAME!")
print("")

name = input("What is your name? ")
print("Okay " + name + ", I am thinking of a secret number from 1 to 10...")
print("Can you guess it?")
print("")

secret = random.randint(1, 10)

while True:
    guess = input("Your guess: ")
    guess = int(guess)

    if guess == secret:
        print("YES! You got it, " + name + "! The number was " + str(secret))
        print("You are a genius!")
        break
    elif guess < secret:
        print("Too low! Try higher!")
    else:
        print("Too high! Try lower!")

print("")
print("Thanks for playing with EMMY AI!")