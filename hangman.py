
import random

# List of words
words = ["python", "java", "computer", "program", "coding"]

# Select a random word
secret_word = random.choice(words)

# Game variables
guessed_letters = []
wrong_guesses = 0
max_wrong_guesses = 6

# Welcome message
print("🎮 Welcome to Hangman Game! 🎯")
print("🧩 Guess the hidden word, one letter at a time!")
print("❤️ You have 6 chances. All the best!")

# Main game loop
while wrong_guesses < max_wrong_guesses:

    display_word = ""

    for letter in secret_word:
        if letter in guessed_letters:
            display_word += letter + " "
        else:
            display_word += "_ "

    print("\n🔤 Word:", display_word)
    print("❤️ Wrong guesses left:", max_wrong_guesses - wrong_guesses)

    # Check winning condition
    if "_" not in display_word:
        print("\n🎉 Congratulations! You won! 🏆")
        break

    # Get user input
    guess = input("👉 Guess one letter: ").lower()

    # Validate input
    if len(guess) != 1 or not guess.isalpha():
        print("⚠️ Please enter only one alphabet.")
        continue

    # Check repeated letters
    if guess in guessed_letters:
        print("🔁 You already guessed that letter.")
        continue

    guessed_letters.append(guess)

    # Check the guess
    if guess in secret_word:
        print("✅ Correct guess!")
    else:
        print("❌ Wrong guess!")
        wrong_guesses += 1

else:
    print("\n😢 Game Over!")
    print("🔑 The correct word was:", secret_word)

print("\n✨ Thanks for playing Hangman! 🎮")
