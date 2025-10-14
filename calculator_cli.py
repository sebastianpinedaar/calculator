"""
Interactive command-line interface for the calculator.
"""

from calculator import Calculator


def display_menu():
    """Display the calculator menu."""
    print("\n" + "=" * 50)
    print("Simple Calculator - Interactive Mode")
    print("=" * 50)
    print("Available operations:")
    print("1. Addition (+)")
    print("2. Subtraction (-)")
    print("3. Multiplication (*)")
    print("4. Division (/)")
    print("5. Power (^)")
    print("6. Modulo (%)")
    print("7. Exit")
    print("=" * 50)


def get_number(prompt):
    """
    Get a number from the user with validation.
    
    Args:
        prompt: The prompt message to display
        
    Returns:
        A float number entered by the user
    """
    while True:
        try:
            value = float(input(prompt))
            return value
        except ValueError:
            print("Invalid input! Please enter a valid number.")


def main():
    """Main function for interactive calculator."""
    calc = Calculator()
    
    print("\nWelcome to the Simple Calculator!")
    
    while True:
        display_menu()
        
        choice = input("\nEnter your choice (1-7): ").strip()
        
        if choice == '7':
            print("\nThank you for using the calculator. Goodbye!")
            break
        
        if choice not in ['1', '2', '3', '4', '5', '6']:
            print("\nInvalid choice! Please select a number between 1 and 7.")
            continue
        
        # Get numbers from user
        num1 = get_number("Enter the first number: ")
        num2 = get_number("Enter the second number: ")
        
        try:
            if choice == '1':
                result = calc.add(num1, num2)
                print(f"\nResult: {num1} + {num2} = {result}")
            
            elif choice == '2':
                result = calc.subtract(num1, num2)
                print(f"\nResult: {num1} - {num2} = {result}")
            
            elif choice == '3':
                result = calc.multiply(num1, num2)
                print(f"\nResult: {num1} * {num2} = {result}")
            
            elif choice == '4':
                result = calc.divide(num1, num2)
                print(f"\nResult: {num1} / {num2} = {result}")
            
            elif choice == '5':
                result = calc.power(num1, num2)
                print(f"\nResult: {num1} ^ {num2} = {result}")
            
            elif choice == '6':
                result = calc.modulo(num1, num2)
                print(f"\nResult: {num1} % {num2} = {result}")
        
        except ValueError as e:
            print(f"\nError: {e}")
        except Exception as e:
            print(f"\nAn unexpected error occurred: {e}")
        
        input("\nPress Enter to continue...")


if __name__ == "__main__":
    main()
