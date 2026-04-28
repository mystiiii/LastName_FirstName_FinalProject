import datetime

def get_letter_grade(score):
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
    for s in scores:
        total += s
    
    return total / len(scores)

def print_report_header():
    current_time = datetime.datetime.now()
    date_str = current_time.strftime("%B %d, %Y - %H:%M:%S")
    print("Grade Report")
    print(f"Date: {date_str}")

def main():
    student_scores = []
    
    print("Student Grade Checker")
    
    while True:
        user_input = input("Enter score or 'done': ")
        
        if user_input.lower() == 'done':
            break
            
        try:
            score = float(user_input)
            if 0 <= score <= 100:
                student_scores.append(score)
                print(f"Grade: {get_letter_grade(score)}")
            else:
                print("Score must be 0-100")
        except ValueError:
            print("Invalid input")
            
    if len(student_scores) > 0:
        print_report_header()
        avg = calculate_average(student_scores)
        print(f"Total scores: {len(student_scores)}")
        print(f"Average: {avg:.2f}")
        print(f"Overall Grade: {get_letter_grade(avg)}")
    else:
        print("No scores entered")

if __name__ == "__main__":
    main()
