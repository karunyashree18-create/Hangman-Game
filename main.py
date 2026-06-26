import random

def play_hangman():
    # 5 predefined words
    words = ["python", "coding", "developer", "computer", "logic"]
    target_word = random.choice(words)
    guessed_letters = []
    attempts = 6

    print("Welcome to Hangman!")

    while attempts > 0:
        # Show the word with underscores for un-guessed letters
        display_word = "".join([char if char in guessed_letters else "_" for char in target_word])
        print(f"\nWord: {display_word}")
        print(f"Attempts left: {attempts}")

        # Check for win condition
        if "_" not in display_word:
            print("Congratulations! You won!")
            return

        guess = input("Guess a letter: ").lower()

        # Input validation and game logic
        if not guess.isalpha() or len(guess) != 1:
            print("Please enter a single letter.")
        elif guess in guessed_letters:
            print("You already guessed that letter.")
        elif guess in target_word:
            guessed_letters.append(guess)
            print("Good job!")
        else:
            attempts -= 1
            guessed_letters.append(guess)
            print("Wrong guess!")

    print(f"\nGame Over! The word was: {target_word}")

if __name__ == "__main__":
    play_hangman()