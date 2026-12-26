import random


class NumberGuessingGame:
    def __init__(self, min_num=1, max_num=100, initial_score=100, penalty=5):
        self.min_num = min_num
        self.max_num = max_num
        self.initial_score = initial_score
        self.penalty = penalty
        self.reset()

    def reset(self):
        """Prepare a new round of the game"""
        self.secret_number = random.randint(self.min_num, self.max_num)
        self.score = self.initial_score
        self.attempts = 0

    def validate_guess(self, user_input: str):
        """
        Validate user input.
        Returns the integer if valid, otherwise None.
        """
        if not user_input.isdigit():
            print("Invalid input. Please enter a number.")
            return None

        guess = int(user_input)

        if (guess < self.min_num) or (guess > self.max_num):
            print(f"Your guess is out of range. Please enter a number between {self.min_num} and {self.max_num}.")
            return None

        return guess

    def play_round(self):
        """Play one full round of the game"""
        print(f"Guess a number between {self.min_num} and {self.max_num} (enter 'q' to quit)")

        while True:
            print("-" * 50)
            user_input = input("Your guess: ").strip().lower()

            if user_input == 'q':
                print("Thank you for playing. Goodbye!")
                return False  # Game ended by user

            guess = self.validate_guess(user_input)
            if guess is None:
                continue

            self.attempts += 1
            print(f"Your guess is: {guess}")

            if guess > self.secret_number:
                print("Your guess is too high. Try again.")
                self.score = max(self.score - self.penalty, 0)
            elif guess < self.secret_number:
                print("Your guess is too low. Try again.")
                self.score = max(self.score - self.penalty, 0)
            else:
                print("Congratulations!!!! You guessed the correct number.")
                print(f"Your score is: {self.score}")
                print(f"Number of attempts: {self.attempts}")
                print("-" * 50)
                return True  # Player won

    def start(self):
        """Start the game and handle play again"""
        print("Welcome to the Number Guessing Game !!")

        while True:
            self.reset()
            won = self.play_round()

            if not won:
                break  # User entered 'q'

            play_again = input("Do you want to play again? (y/n): ").strip().lower()
            if play_again != 'y':
                print("Thank you for playing. Goodbye!")
                break


if __name__ == "__main__":
    game = NumberGuessingGame()
    game.start()