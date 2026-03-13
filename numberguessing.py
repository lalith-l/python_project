import random

def guessing_game():
    print("=== Number Guessing Game ===")
    print("I'm thinking of a number between 1 and 100")
    
    secret = random.randint(1, 100)
    attempts = 0
    max_attempts = 7
    
    while attempts < max_attempts:
        try:
            guess = int(input(f"Guess #{attempts + 1}: "))
            attempts += 1
            
            if guess == secret:
                print(f"🎉 Congratulations! You got it in {attempts} attempts!")
                return
            elif guess < secret:
                print("Too low!")
            else:
                print("Too high!")
                
            remaining = max_attempts - attempts
            if remaining > 0:
                print(f"You have {remaining} attempts left\n")
        
        except ValueError:
            print("Please enter a valid number")
            attempts -= 1  # Don't count invalid input
    
    print(f"Game over! The number was {secret}")
if __name__ == "__main__":
    guessing_game()  # Replace with actual function name