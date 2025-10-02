import random
from words import words

# hangman_art in form dict
hangman_art = {
    0: (" ",
        " ",
        " "),
    1: (" o ",
        " ",
        " "),
    2: (" o ",
        " | ",
        " "),
    3: (" o ",
        "/| ",
        " "),
    4: (" o ",
        "/|\\",
        " "),
    5: (" o ",
        "/|\\",
        "/ "),
    6: (" o ",
        "/|\\",
        "/ \\")
}

def display_man(wrong_guesses):
    print("-" * 20) 
    for line in hangman_art[wrong_guesses]:
        print(line)
    print("-" * 20)
    print("\n")

def display_hint(hint):
    print(" ".join(hint))

def display_answer(answer):
    print("The answer is: " + " ".join(answer))

def main():
    answer = random.choice(words)
    hint = ["_"] * len(answer)
    wrong_guesses = 0
    guessed_letters = set()
    is_running = True

    while is_running:
        display_man(wrong_guesses)
        display_hint(hint)
        guess = input("\nEnter a lower: ").lower()

        if (len(guess) != 1) or not guess.isalpha():
            print("Invalid input")
            continue

        if guess in guessed_letters:
            print(f"{guess} already done.")
            continue
        guessed_letters.add(guess)

        if guess in answer:
            for i in range(len(answer)):
                if answer[i] == guess:
                    hint[i] = guess
        else: 
            wrong_guesses += 1
        
        if "_" not in hint:
            display_man(wrong_guesses)
            display_answer(answer)
            print("----------------- YOU WIN !!--------------------\n\n\n\n")
            is_running = False

        elif wrong_guesses >= len(hangman_art) - 1:
            display_man(wrong_guesses)
            display_answer(answer)
            print("----------------- YOU LOSE !!--------------------\n\n\n\n")
            is_running = False

if __name__ == "__main__":
    main()