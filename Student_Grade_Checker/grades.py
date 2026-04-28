import datetime

def get_honor_status(average):
    if average >= 98:
        return "With highest honors"
    elif average >= 95:
        return "With high honors"
    elif average >= 90:
        return "With honors"
    elif average >= 75:
        return "Pass"
    else:
        return "Fail"

def print_report_header():
    current_time = datetime.datetime.now()
    date_str = current_time.strftime("%B %d, %Y - %H:%M:%S")
    print("\nGrade Report")
    print(f"Date: {date_str}")

def main():
    print("Student Grade Checker")
    
    while True:
        try:
            num_subjects = int(input("How many subjects? "))
            if num_subjects > 0:
                break
            else:
                print("Please enter a positive number.")
        except ValueError:
            print("Invalid input")
            
    total_score = 0
    
    for i in range(1, num_subjects + 1):
        while True:
            try:
                score = float(input(f"subject {i}: "))
                if 0 <= score <= 100:
                    total_score += score
                    break
                else:
                    print("Score must be 0-100")
            except ValueError:
                print("Invalid input")
                
    average = total_score / num_subjects
    
    print_report_header()
    print(f"Total subjects: {num_subjects}")
    print(f"Average: {average:.2f}")
    print(f"Status: {get_honor_status(average)}")

if __name__ == "__main__":
    main()
