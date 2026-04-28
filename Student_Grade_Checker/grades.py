import datetime

def get_letter_grade(score):
    # Conditionals to determine letter grade
    if score >= 90:
        return 'A'
    elif score >= 80:
        return 'B'
    elif score >= 70:
        return 'C'
    elif score >= 60:
        return 'D'
    else:
        return 'F'

def calculate_average(scores):
    if len(scores) == 0:
        return 0.0
    
    total = 0
    # Loop to add up all scores
    for s in scores:
        total += s
    
    return total / len(scores)

def print_report_header():
    # Meaningful use of datetime module
    current_time = datetime.datetime.now()
    date_str = current_time.strftime("%B %d, %Y - %H:%M:%S")
    print("\n===============================")
    print("     STUDENT GRADE REPORT")
    print(f" Generated: {date_str}")
    print("===============================")

def main():
    student_scores = []
    
    print("Welcome to the Student Grade Checker!")
    print("Enter student scores (0-100). Type 'done' to finish.")
    
    # Loop to keep asking for scores
    while True:
        user_input = input("Enter score: ")
        
        if user_input.lower() == 'done':
            break
            
        try:
            score = float(user_input)
            if 0 <= score <= 100:
                student_scores.append(score)
                print(f"Score {score} recorded. Letter Grade: {get_letter_grade(score)}")
            else:
                print("Error: Score must be between 0 and 100.")
        except ValueError:
            print("Invalid input. Please enter a number or 'done'.")
            
    if len(student_scores) > 0:
        print_report_header()
        avg = calculate_average(student_scores)
        print(f"Total scores entered: {len(student_scores)}")
        print(f"Class Average: {avg:.2f}")
        print(f"Overall Class Grade: {get_letter_grade(avg)}")
        print("===============================")
    else:
        print("No scores were entered. Goodbye!")

if __name__ == "__main__":
    main()
