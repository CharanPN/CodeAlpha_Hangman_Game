import random

def display_word(secret_word, guessed):
    print("\nSecret Word :", end=" ")
    for ch in secret_word:
        if ch in guessed:
            print(ch, end="")
        else:
            print("_", end="")
    print()


def main():
    words = ["car", "book", "apple", "dog", "cloud"]
    secret_word = random.choice(words)
    incorrect_guess = 0
    score = 10
    guessed = set()

    print("Hangman Game".center(140, "*"))
    print(f"Initial Score : {score}")
    
    display_word(secret_word, guessed)

    while incorrect_guess < 6 and not all(ch in guessed for ch in secret_word):

        print(f"\nYou are left with {6 - incorrect_guess} guesses")

        guess_input = input("Guess a character : ").strip().lower()

        if not guess_input:
            print("Please enter a letter.")
            continue

        guess = guess_input[0]

        if guess in guessed:
            print(f"Already guessed '{guess}'")
            continue

        guessed.add(guess)

        if guess in secret_word:
            score += 1
        else:
            incorrect_guess += 1
            score -= 1

        display_word(secret_word, guessed)

    if all(ch in guessed for ch in secret_word):
        print("\nCongratulations! You won!")
    else:
        print("\nHanged! the Hangman")
        print("\nGame Over! The word was:", secret_word)

    print(f"\nScore : {score}")
    print("*" * 140)


if __name__ == "__main__":
    main()