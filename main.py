# Generate a random number between 1 and 6
secret_number = randint(1, 6)
# Ask the user for their guess
user_guess = game.ask_for_number("Pick a number from 1 to 6", 1)
# Check if the guess matches the secret number
if user_guess == secret_number:
    game.splash("You got it right!")
else:
    game.splash("You f%$king monkey!!! The correct number was: " + ("" + str(secret_number)))