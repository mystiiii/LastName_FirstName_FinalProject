import random

def display_welcome():
    print("Simple Quiz Game")
    print("Answer the questions")
    print("-------------------------------------------------")

def check_answer(user_answer, correct_answer):
    if user_answer.strip().lower() == correct_answer.lower():
        return True
    else:
        return False

def play_game():
    display_welcome()
    
    while True:
        player_score = 0
        
        print("\nQuestion: What is the capital of the Philippines?")
        user_input1 = input("Your answer: ")
        answer1 = check_answer(user_input1, "manila")
        if answer1:
            print("Correct!")
            player_score += 1
        else:
            print("Wrong! The correct answer was manila")
            
        first_number = random.randint(1, 30)
        second_number = random.randint(1, 30)
        answer2 = str(first_number + second_number)
        
        print(f"\nQuestion: What is {first_number} + {second_number}?")
        user_input2 = input("Your answer: ")
        answer2 = check_answer(user_input2, answer2)
        if answer2:
            print("Correct!")
            player_score += 1
        else:
            print(f"Wrong! The correct answer was {answer2}")

        print("\nQuestion: What color is the sky on a clear day?")
        user_input3 = input("Your answer: ")
        answer3 = check_answer(user_input3, "blue")
        if answer3:
            print("Correct!")
            player_score += 1
        else:
            print("Wrong! The correct answer was blue")
            
        print("\nQuestion: How many days are in a leap year?")
        user_input4 = input("Your answer: ")
        answer4 = check_answer(user_input4, "366")
        if answer4:
            print("Correct!")
            player_score += 1
        else:
            print("Wrong! The correct answer was 366")
            
        print(f"\nGame Over! You scored {player_score} out of 4.")
        
        play_again = input("\nDo you want to play again? (yes/no): ")
        if play_again.lower() != 'yes':
            break

if __name__ == "__main__":
    play_game()
