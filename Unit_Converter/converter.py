import sys

def show_menu():
    print("\nUnit Converter")
    print("1. cm to inches")
    print("2. inches to cm")
    print("3. kg to lbs")
    print("4. lbs to kg")
    print("5. Exit")

def get_value():
    while True:
        try:
            val = float(input("Value: "))
            return val
        except ValueError:
            print("Invalid number")

def convert_units(choice, value):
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
        choice = input("Choice: ")
        
        if choice == '5':
            sys.exit()
            
        if choice in ['1', '2', '3', '4']:
            amount = get_value()
            result = convert_units(choice, amount)
            
            if choice == '1':
                print(f"{amount} cm = {result:.2f} inches")
            elif choice == '2':
                print(f"{amount} inches = {result:.2f} cm")
            elif choice == '3':
                print(f"{amount} kg = {result:.2f} lbs")
            elif choice == '4':
                print(f"{amount} lbs = {result:.2f} kg")
        else:
            print("Invalid selection")

if __name__ == "__main__":
    main()
