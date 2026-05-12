# Generate a random number between 1 and 6
itsnumber = randint(1, 6)
# Ask the user for their guess
guess = game.ask_for_number("Pick a number from 1 to 6", 1)
# Check if the guess matches the secret number
if guess == itsnumber:
    game.splash("You got it right!")
else:
    if guess < 1:
        game.splash("Ha! very funny...Try again")
    else:
        # Tell them they are wrong and reveal the correct number
        game.splash("WRONG!!The correct number was: " + ("" + str(itsnumber)))