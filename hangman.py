import random

# 1. Setup our word database
WORDS = ["python", "programming", "developer", "college", "computer", "algorithm"]

def choose_word(word_list):
    """Picks a random word from the provided list."""
    return random.choice(word_list)

def display_word(secret_word, guessed_letters):
    """
    Loops through the secret word. 
    Returns a string of revealed letters and underscores.
    Example: 'p _ t h _ n'
    """
    displayed_result = []
    for letter in secret_word:
        if letter in guessed_letters:
            displayed_result.append(letter)
        else:
            displayed_result.append("_")
    
    # Join the list into a single string separated by spaces for neat formatting
    return " ".join(displayed_result)

def play_game():
    """The main function that runs the game loop."""
    print("=== Welcome to Hangman! ===")
    
    # Initialize our game variables
    secret_word = choose_word(WORDS)
    guessed_letters = []
    wrong_letters = []  # Tracks incorrect guesses to display to the user
    turns_left = 6
    
    # Keep the game running using a while loop
    while turns_left > 0:
        print("\n" + "="*30)
        print(f"Turns remaining: {turns_left}")
        if wrong_letters:
            print("Incorrect letters guessed:", ", ".join(wrong_letters))
            
        # Show current progress (e.g., "p _ t h _ n")
        current_display = display_word(secret_word, guessed_letters)
        print("Word to guess:", current_display)
        
        # Win Condition Check
        if "_" not in current_display:
            print("\n🎉 Congratulations! You guessed the word and won!")
            break
            
        # Get input from the user
        guess = input("Guess a letter: ").lower()
        
        # Validation: Ensure it's exactly 1 alphabetical character
        if len(guess) != 1 or not guess.isalpha():
            print("❌ Invalid input. Please enter a single letter.")
            continue
            
        # Check if they already guessed it
        if guess in guessed_letters:
            print(f"⚠️ You already guessed '{guess}'. Try a different letter.")
            continue
            
        # Add the new guess to our master list of guesses
        guessed_letters.append(guess)
        
        # --- Processing the Guess ---
        if guess in secret_word:
            print(f"✅ Good job! '{guess}' is in the word.")
        else:
            print(f"❌ Oops! '{guess}' is not in the word.")
            wrong_letters.append(guess)
            turns_left -= 1  # Deduct a life for a wrong answer
        
    else:
        # This runs if the while loop completes naturally (turns_left hits 0)
        print("\n" + "="*30)
        print("💀 Game Over! You ran out of turns.")
        print(f"The correct word was: {secret_word}")

# This ensures the game runs when you execute the script
if __name__ == "__main__":
    play_game()