import random

def display_welcome():
    print("Welcome to the Simple Quiz Game!")
    print("Answer the questions to the best of your ability.")
    print("-------------------------------------------------")

def check_answer(user_answer, correct_answer):
    # Returns True if answer matches, False otherwise
    if user_answer.strip().lower() == correct_answer.lower():
        return True
    else:
        return False

def play_game():
    display_welcome()
    
    questions = [
        {"q": "What is the capital of France?", "a": "paris"},
        {"q": "What is 5 + 7?", "a": "12"},
        {"q": "What color is the sky on a clear day?", "a": "blue"},
        {"q": "How many days are in a leap year?", "a": "366"}
    ]
    
    # Meaningful use of standard module
    random.shuffle(questions)
    
    score = 0
    # Loop over questions
    for item in questions:
        print("\nQuestion:", item["q"])
        answer = input("Your answer: ")
        
        is_correct = check_answer(answer, item["a"])
        
        # Conditionals for checking correctness
        if is_correct:
            print("Correct!")
            score += 1
        else:
            print(f"Wrong! The correct answer was {item['a']}")
            
    print(f"\nGame Over! You scored {score} out of {len(questions)}.")

if __name__ == "__main__":
    play_game()
