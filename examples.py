"""
Examples demonstrating various calculator use cases.
"""

from calculator import Calculator


def basic_operations_example():
    """Demonstrate basic arithmetic operations."""
    print("\n" + "=" * 60)
    print("Example 1: Basic Operations")
    print("=" * 60)
    
    calc = Calculator()
    
    # Basic arithmetic
    a, b = 25, 5
    print(f"\nGiven two numbers: a = {a}, b = {b}")
    print(f"  Addition:       {a} + {b} = {calc.add(a, b)}")
    print(f"  Subtraction:    {a} - {b} = {calc.subtract(a, b)}")
    print(f"  Multiplication: {a} * {b} = {calc.multiply(a, b)}")
    print(f"  Division:       {a} / {b} = {calc.divide(a, b)}")
    print(f"  Power:          {a} ^ {b} = {calc.power(a, b)}")
    print(f"  Modulo:         {a} % {b} = {calc.modulo(a, b)}")


def decimal_operations_example():
    """Demonstrate operations with decimal numbers."""
    print("\n" + "=" * 60)
    print("Example 2: Working with Decimals")
    print("=" * 60)
    
    calc = Calculator()
    
    a, b = 10.5, 2.5
    print(f"\nGiven two decimal numbers: a = {a}, b = {b}")
    print(f"  Addition:       {a} + {b} = {calc.add(a, b)}")
    print(f"  Subtraction:    {a} - {b} = {calc.subtract(a, b)}")
    print(f"  Multiplication: {a} * {b} = {calc.multiply(a, b)}")
    print(f"  Division:       {a} / {b} = {calc.divide(a, b)}")
    print(f"  Power:          {a} ^ {b} = {calc.power(a, b):.2f}")


def negative_numbers_example():
    """Demonstrate operations with negative numbers."""
    print("\n" + "=" * 60)
    print("Example 3: Working with Negative Numbers")
    print("=" * 60)
    
    calc = Calculator()
    
    a, b = -15, 3
    print(f"\nGiven: a = {a}, b = {b}")
    print(f"  Addition:       {a} + {b} = {calc.add(a, b)}")
    print(f"  Subtraction:    {a} - {b} = {calc.subtract(a, b)}")
    print(f"  Multiplication: {a} * {b} = {calc.multiply(a, b)}")
    print(f"  Division:       {a} / {b} = {calc.divide(a, b):.2f}")
    
    a, b = -8, -2
    print(f"\nGiven: a = {a}, b = {b}")
    print(f"  Addition:       {a} + {b} = {calc.add(a, b)}")
    print(f"  Subtraction:    {a} - {b} = {calc.subtract(a, b)}")
    print(f"  Multiplication: {a} * {b} = {calc.multiply(a, b)}")
    print(f"  Division:       {a} / {b} = {calc.divide(a, b)}")


def chained_operations_example():
    """Demonstrate chaining multiple operations."""
    print("\n" + "=" * 60)
    print("Example 4: Chained Operations")
    print("=" * 60)
    
    calc = Calculator()
    
    # Calculate: ((10 + 5) * 2) / 3
    print("\nCalculating: ((10 + 5) * 2) / 3")
    step1 = calc.add(10, 5)
    print(f"  Step 1: 10 + 5 = {step1}")
    step2 = calc.multiply(step1, 2)
    print(f"  Step 2: {step1} * 2 = {step2}")
    result = calc.divide(step2, 3)
    print(f"  Step 3: {step2} / 3 = {result:.2f}")
    print(f"  Final result: {result:.2f}")
    
    # Calculate: 2^3 + 10 - 4
    print("\nCalculating: 2^3 + 10 - 4")
    step1 = calc.power(2, 3)
    print(f"  Step 1: 2^3 = {step1}")
    step2 = calc.add(step1, 10)
    print(f"  Step 2: {step1} + 10 = {step2}")
    result = calc.subtract(step2, 4)
    print(f"  Step 3: {step2} - 4 = {result}")
    print(f"  Final result: {result}")


def error_handling_example():
    """Demonstrate error handling."""
    print("\n" + "=" * 60)
    print("Example 5: Error Handling")
    print("=" * 60)
    
    calc = Calculator()
    
    print("\nAttempting to divide by zero:")
    try:
        result = calc.divide(100, 0)
        print(f"  Result: {result}")
    except ValueError as e:
        print(f"  Error caught: {e}")
    
    print("\nAttempting modulo with zero divisor:")
    try:
        result = calc.modulo(100, 0)
        print(f"  Result: {result}")
    except ValueError as e:
        print(f"  Error caught: {e}")
    
    print("\nProper usage with valid values:")
    print(f"  100 / 5 = {calc.divide(100, 5)}")
    print(f"  100 % 7 = {calc.modulo(100, 7)}")


def real_world_example():
    """Demonstrate real-world use case."""
    print("\n" + "=" * 60)
    print("Example 6: Real-world Scenario - Restaurant Bill Split")
    print("=" * 60)
    
    calc = Calculator()
    
    # Calculate bill split among friends
    total_bill = 145.80
    num_people = 4
    tip_percentage = 18
    
    print(f"\nTotal bill: ${total_bill}")
    print(f"Number of people: {num_people}")
    print(f"Tip percentage: {tip_percentage}%")
    
    # Calculate tip
    tip_decimal = calc.divide(tip_percentage, 100)
    tip_amount = calc.multiply(total_bill, tip_decimal)
    print(f"\nTip amount: ${tip_amount:.2f}")
    
    # Calculate total with tip
    total_with_tip = calc.add(total_bill, tip_amount)
    print(f"Total with tip: ${total_with_tip:.2f}")
    
    # Split among people
    per_person = calc.divide(total_with_tip, num_people)
    print(f"Amount per person: ${per_person:.2f}")


def main():
    """Run all examples."""
    print("\n" + "=" * 60)
    print("CALCULATOR EXAMPLES AND USE CASES")
    print("=" * 60)
    
    basic_operations_example()
    decimal_operations_example()
    negative_numbers_example()
    chained_operations_example()
    error_handling_example()
    real_world_example()
    
    print("\n" + "=" * 60)
    print("End of examples")
    print("=" * 60 + "\n")


if __name__ == "__main__":
    main()
