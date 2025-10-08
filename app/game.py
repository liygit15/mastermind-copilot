# Wave 1
# generate_code 
# - takes no arguments  
# - returns a list of 4 letters
# - each letter must be one of: R, O, Y, G, B, P
import random   
def generate_code():
    letters = ['R', 'O', 'Y', 'G', 'B', 'P']
    return [random.choice(letters) for _ in range(4)]


def validate_guess(guess):
    valid_letters = {'R', 'O', 'Y', 'G', 'B', 'P'}
    if len(guess) != 4:
        return False
    for letter in guess:
        if letter.upper() not in valid_letters:
            return False
    return True

def check_code_guessed(guess, code):
    """Return True if the guess matches the code exactly (case-insensitive), otherwise False.

    Parameters
    - guess: list of 4 letters representing the user's guess
    - code: list of 4 letters representing the secret code
    """
    # Compare both lists by normalizing letters to uppercase so comparison is case-insensitive
    
    return [letter.upper() for letter in guess] == code

# Wave 2
# Add your Wave 2 functions here



# Wave 3
# Add your Wave 3 functions here
