import random

# 5 predefined words - no file or API needed
words = ["elephant", "guitar", "mountain", "sunshine", "library"]

word = random.choice(words)
guessed_letters = []
wrong_guesses = 0
max_wrong = 6


def show_progress(word, guessed_letters):
    """Shows the word with unguessed letters as underscores."""
    display = [letter if letter in guessed_letters else "_" for letter in word]
    return " ".join(display)


print("Welcome to Hangman!")
print(f"The word has {len(word)} letters. You have {max_wrong} wrong guesses allowed.\n")

while wrong_guesses < max_wrong:
    print("Word:", show_progress(word, guessed_letters))
    print(f"Wrong guesses: {wrong_guesses}/{max_wrong}")
    if guessed_letters:
        print("Guessed letters:", ", ".join(guessed_letters))

    guess = input("\nGuess a letter: ").lower().strip()

    if len(guess) != 1 or not guess.isalpha():
        print("Please enter a single letter.\n")
        continue

    if guess in guessed_letters:
        print("You already guessed that letter.\n")
        continue

    guessed_letters.append(guess)

    if guess in word:
        print("Correct!\n")
        if all(letter in guessed_letters for letter in word):
            print("Word:", show_progress(word, guessed_letters))
            print(f"\nYou won! The word was '{word}'.")
            break
    else:
        wrong_guesses += 1
        print(f"Wrong! {max_wrong - wrong_guesses} guesses left.\n")

if wrong_guesses == max_wrong:
    print("Word:", show_progress(word, guessed_letters))
    print(f"\nYou lost! The word was '{word}'.")
