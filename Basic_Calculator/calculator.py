import math

def display_menu():
    print("\n--- Basic Calculator ---")
    print("1. Addition")
    print("2. Subtraction")
    print("3. Multiplication")
    print("4. Division")
    print("5. Square Root")
    print("6. Exit")

def get_number(prompt):
    # Loop until valid input is given
    while True:
        try:
            num = float(input(prompt))
            return num
        except ValueError:
            print("Invalid input. Please enter a number.")

def calculate_operation(choice, num1, num2=0):
    # Conditionals to choose the operation
    if choice == '1':
        return num1 + num2
    elif choice == '2':
        return num1 - num2
    elif choice == '3':
        return num1 * num2
    elif choice == '4':
        if num2 == 0:
            return "Error: Division by zero"
        return num1 / num2
    elif choice == '5':
        # Meaningful use of math module
        if num1 < 0:
            return "Error: Cannot square root negative numbers"
        return math.sqrt(num1)
    else:
        return "Invalid choice"

def main():
    while True:
        display_menu()
        choice = input("Enter your choice (1-6): ")
        
        if choice == '6':
            print("Goodbye!")
            break
            
        if choice in ['1', '2', '3', '4']:
            num1 = get_number("Enter first number: ")
            num2 = get_number("Enter second number: ")
            result = calculate_operation(choice, num1, num2)
            print(f"Result: {result}")
        elif choice == '5':
            num1 = get_number("Enter the number: ")
            result = calculate_operation(choice, num1)
            print(f"Result: {result}")
        else:
            print("Please select a valid option from 1 to 6.")

if __name__ == "__main__":
    main()
