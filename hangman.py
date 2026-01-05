import random
import time

class HangmanGame:
    def __init__(self):
        self.words = ["python", "developer", "computer", "algorithm", "hangman"]
        self.max_attempts = 6
        self.time_limit = 60
        self.score = 0

    def start_game(self):
        print(" Welcome to Hangman Game")

        while True:
            self.reset_round()
            self.play_round()

            if self.game_over:
                print("\nFinal Score:", self.score)
                break

    def reset_round(self):
        self.secret_word = random.choice(self.words)
        self.display_word = ["_"] * len(self.secret_word)
        self.attempts = 0
        self.start_time = time.time()
        self.hint_used = False
        self.game_over = False

    def play_round(self):
        while not self.game_over:
            remaining_time = self.time_limit - int(time.time() - self.start_time)

            if remaining_time <= 0:
                print("\n Time Up! Word was:", self.secret_word)
                self.game_over = True
                break

            print("\nWord:", " ".join(self.display_word))
            print("Attempts Left:", self.max_attempts - self.attempts)
            print("Score:", self.score)
            print("Time Left:", remaining_time, "seconds")

            guess = input("Enter full word or 'hint': ").lower().strip()

            if guess == "hint":
                self.use_hint()
                continue

            if not guess.isalpha():
                print(" Invalid input")
                continue

            if guess != self.secret_word:
                self.attempts += 1
                self.score = max(0, self.score - 2)
                print(" Wrong word")

                if self.attempts >= self.max_attempts:
                    print(" Game Over! Word was:", self.secret_word)
                    self.game_over = True
            else:
                self.display_word = list(self.secret_word)
                self.score += 10
                print(" Correct Word!")
                break

    def use_hint(self):
        if self.hint_used:
            print(" Hint already used")
            return

        hidden = [i for i, ch in enumerate(self.display_word) if ch == "_"]
        if hidden:
            index = random.choice(hidden)
            self.display_word[index] = self.secret_word[index]
            self.score = max(0, self.score - 1)
            self.hint_used = True
            print(" One letter revealed")


if __name__ == "__main__":
    game = HangmanGame()
    game.start_game()
