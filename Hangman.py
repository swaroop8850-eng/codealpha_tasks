
import random

words = ["python", "computer", "program", "keyboard", "developer"]

secret_word = random.choice(words)

guessed_letters = []

max_guesses = 6
incorrect_guesses = 0

print("================================")
print("      WELCOME TO HANGMAN!")
print("================================")
print("Guess the word one letter at a time.")
print("You have 6 incorrect guesses available.\n")

while incorrect_guesses < max_guesses:

    display_word = ""

    for letter in secret_word:
        if letter in guessed_letters:
            display_word += letter + " "
        else:
            display_word += "_ "

    print("\nWord:", display_word)
    print("Incorrect guesses:", incorrect_guesses, "/", max_guesses)
    
    if guessed_letters:
        print("Guessed letters:", ", ".join(guessed_letters))

    if "_" not in display_word:
        print("\nCongratulations! You guessed the word!")
        break

    guess = input("\nEnter a letter: ").lower().strip()

    if len(guess) != 1 or not guess.isalpha():
        print("Please enter only one alphabet letter.")

    elif guess in guessed_letters:
        print("You have already guessed that letter!")

    else:
        guessed_letters.append(guess)

        if guess in secret_word:
            print("Correct guess!")

        else:
            incorrect_guesses += 1
            print("Wrong guess!")

if "_" not in display_word:
    print("\nYOU WIN!")
else:
    print("\nGAME OVER!")
    print("The correct word was:", secret_word)

print("\nThanks for playing Hangman!")
