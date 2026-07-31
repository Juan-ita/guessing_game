import random

num = random.randint(1,100)

print("Choose a difficulty level:")
print("1. Easy (10 guessses)")
print("2. Medium (7 guesses)")
print("3. Hard (5 guesses)")

choice  = input("Enter your choice (1,2 or 3): ")

if choice == "1":
    guesses = 10
elif choice == "2":
    guesses = 7
else:
    guesses = 5

# HINTS
# container
wrong = 0

# Loop until the guesses are finished
while guesses > 0:
    # Ask the user to guess
    guess = int(input("Enter your guess: "))

    if guess == num:
        print("Congratulations! You guessed the right number!")
        break
    elif guess < num :
        print("Too Low!")
        # Increment
        wrong = wrong + 1
    else:
        print("Too high!")
        # Increment
        wrong = wrong + 1
        # Hint after 3 wrongs
    if wrong == 3:
         if num % 2 == 0:
           print("Hint: The number is even.")
         else:
          print("Hint: The number is odd.")


    # Reduce the number of guesses
    guesses = guesses - 1
    print("Guesses left:", guesses)

# if the user runs out of guesses
if guesses == 0:
    print("Game over!")
    print("The correct number was:", num)

# SAVE THE HIGHEST SCORE
name = input("Enter your name: ")

file = open("highschores.txt", "a")
file.write(name + "-" + str(guesses) + "guesses left \n")
file.close()

print("Score saved!")

