import random

class Hangman:
    def __init__(self, words, max_attempts=6):
        self.words = words
        self.word = random.choice(self.words).lower()
        self.max_attempts = max_attempts
        self.attempts_left = self.max_attempts
        self.guessed_letters = set()
        self.correct_guesses = set()

    def display_word(self):
        display = " ".join([letter if letter in self.correct_guesses else '_' for letter in self.word])
        print(display)

    def guess(self, letter):
        letter = letter.lower()
        if len(letter) != 1 or not letter.isalpha():
            print("Please guess a single letter.")
            return

        if letter in self.guessed_letters:
            print("You have already guessed this letter.")
            return

        self.guessed_letters.add(letter)

        if letter in self.word:
            self.correct_guesses.add(letter)
            print("Good guess!")
            # Check for a win
            if self.correct_guesses == set(self.word):
                print(f"Congratulations! You've guessed the word: {self.word}")
                self.attempts_left = 0  
        else:
            self.attempts_left -= 1
            if self.attempts_left > 0:
                print(f"Wrong guess! You have {self.attempts_left} attempts left.")
            else:
                print(f"Game over! The word was: {self.word}")

    def game_status(self):
        print("\nCurrent word: ")
        self.display_word()
        print(f"Attempts left: {self.attempts_left}")

        if self.guessed_letters:
            print(f"Guessed letters: {', '.join(sorted(self.guessed_letters))}")

def play_game():
    words = ['python', 'hangman', 'programming', 'developer', 'computer']
    game = Hangman(words)

    print("Welcome to Hangman!")
    print("Try to guess the word.")

    while game.attempts_left > 0:
        game.game_status()
        user_guess = input("Guess a letter: ").lower()
        game.guess(user_guess)

play_game()