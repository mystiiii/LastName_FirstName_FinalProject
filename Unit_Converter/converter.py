import sys

def show_menu():
    print("\n--- Unit Converter ---")
    print("1. Centimeters to Inches")
    print("2. Inches to Centimeters")
    print("3. Kilograms to Pounds")
    print("4. Pounds to Kilograms")
    print("5. Exit Program")

def get_value():
    # Loop to validate input
    while True:
        try:
            val = float(input("Enter the value to convert: "))
            return val
        except ValueError:
            print("Invalid input! Please enter a valid number.")

def convert_units(choice, value):
    # Conditionals to determine the conversion formula
    if choice == '1':
        return value / 2.54
    elif choice == '2':
        return value * 2.54
    elif choice == '3':
        return value * 2.20462
    elif choice == '4':
        return value / 2.20462
    else:
        return 0.0

def main():
    while True:
        show_menu()
        choice = input("Enter choice (1-5): ")
        
        if choice == '5':
            print("Goodbye!")
            # Meaningful use of sys module to exit the script
            sys.exit()
            
        if choice in ['1', '2', '3', '4']:
            amount = get_value()
            result = convert_units(choice, amount)
            
            if choice == '1':
                print(f"{amount} cm is {result:.2f} inches.")
            elif choice == '2':
                print(f"{amount} inches is {result:.2f} cm.")
            elif choice == '3':
                print(f"{amount} kg is {result:.2f} lbs.")
            elif choice == '4':
                print(f"{amount} lbs is {result:.2f} kg.")
        else:
            print("Invalid selection. Please choose a number from the menu.")

if __name__ == "__main__":
    main()
