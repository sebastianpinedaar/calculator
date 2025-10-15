"""
Example usage script for the Simple Calculator.

This script demonstrates various ways to use the Calculator class,
including basic operations, error handling, and chaining operations.
"""

from calculator import Calculator


def basic_operations_example() -> None:
    """
    Demonstrate basic arithmetic operations.
    
    Shows how to use add, subtract, multiply, and divide methods
    with various types of numbers.
    """
    print("=" * 60)
    print("BASIC OPERATIONS EXAMPLE")
    print("=" * 60)
    
    calc = Calculator()
    
    # Addition
    print("\n1. Addition:")
    print(f"   calc.add(15, 7) = {calc.add(15, 7)}")
    print(f"   calc.add(-10, 25) = {calc.add(-10, 25)}")
    print(f"   calc.add(3.14, 2.86) = {calc.add(3.14, 2.86)}")
    
    # Subtraction
    print("\n2. Subtraction:")
    print(f"   calc.subtract(20, 8) = {calc.subtract(20, 8)}")
    print(f"   calc.subtract(5, 15) = {calc.subtract(5, 15)}")
    print(f"   calc.subtract(100.5, 0.5) = {calc.subtract(100.5, 0.5)}")
    
    # Multiplication
    print("\n3. Multiplication:")
    print(f"   calc.multiply(6, 7) = {calc.multiply(6, 7)}")
    print(f"   calc.multiply(-4, 5) = {calc.multiply(-4, 5)}")
    print(f"   calc.multiply(2.5, 3.2) = {calc.multiply(2.5, 3.2)}")
    
    # Division
    print("\n4. Division:")
    print(f"   calc.divide(100, 4) = {calc.divide(100, 4)}")
    print(f"   calc.divide(22, 7) = {calc.divide(22, 7)}")
    print(f"   calc.divide(-50, 10) = {calc.divide(-50, 10)}")


def advanced_operations_example() -> None:
    """
    Demonstrate advanced operations like power and square root.
    
    Shows how to use power and square_root methods with
    various inputs.
    """
    print("\n" + "=" * 60)
    print("ADVANCED OPERATIONS EXAMPLE")
    print("=" * 60)
    
    calc = Calculator()
    
    # Power operations
    print("\n1. Power Operations:")
    print(f"   calc.power(3, 2) = {calc.power(3, 2)}")
    print(f"   calc.power(2, 10) = {calc.power(2, 10)}")
    print(f"   calc.power(5, -1) = {calc.power(5, -1)}")
    print(f"   calc.power(8, 1/3) = {calc.power(8, 1/3)}")  # Cube root
    
    # Square root operations
    print("\n2. Square Root Operations:")
    print(f"   calc.square_root(144) = {calc.square_root(144)}")
    print(f"   calc.square_root(2) = {calc.square_root(2)}")
    print(f"   calc.square_root(0.25) = {calc.square_root(0.25)}")


def error_handling_example() -> None:
    """
    Demonstrate proper error handling.
    
    Shows how the calculator handles various error conditions
    and how to catch and handle exceptions.
    """
    print("\n" + "=" * 60)
    print("ERROR HANDLING EXAMPLE")
    print("=" * 60)
    
    calc = Calculator()
    
    # Division by zero
    print("\n1. Division by Zero:")
    try:
        result = calc.divide(42, 0)
        print(f"   Result: {result}")
    except ZeroDivisionError as e:
        print(f"   ✓ Caught ZeroDivisionError: {e}")
    
    # Square root of negative number
    print("\n2. Square Root of Negative Number:")
    try:
        result = calc.square_root(-16)
        print(f"   Result: {result}")
    except ValueError as e:
        print(f"   ✓ Caught ValueError: {e}")
    
    # Invalid type for addition
    print("\n3. Invalid Type (String instead of Number):")
    try:
        result = calc.add("10", 5)
        print(f"   Result: {result}")
    except TypeError as e:
        print(f"   ✓ Caught TypeError: {e}")
    
    # Negative base with fractional exponent
    print("\n4. Negative Base with Fractional Exponent:")
    try:
        result = calc.power(-4, 0.5)
        print(f"   Result: {result}")
    except ValueError as e:
        print(f"   ✓ Caught ValueError: {e}")


def chained_operations_example() -> None:
    """
    Demonstrate chaining multiple operations together.
    
    Shows how to use the result of one operation as input
    to another operation for complex calculations.
    """
    print("\n" + "=" * 60)
    print("CHAINED OPERATIONS EXAMPLE")
    print("=" * 60)
    
    calc = Calculator()
    
    print("\n1. Calculate: (5 + 3) * 2")
    step1 = calc.add(5, 3)
    print(f"   Step 1: 5 + 3 = {step1}")
    step2 = calc.multiply(step1, 2)
    print(f"   Step 2: {step1} * 2 = {step2}")
    print(f"   Final Result: {step2}")
    
    print("\n2. Calculate: (100 - 20) / 4")
    step1 = calc.subtract(100, 20)
    print(f"   Step 1: 100 - 20 = {step1}")
    step2 = calc.divide(step1, 4)
    print(f"   Step 2: {step1} / 4 = {step2}")
    print(f"   Final Result: {step2}")
    
    print("\n3. Calculate: √(3² + 4²)  [Pythagorean theorem]")
    step1 = calc.power(3, 2)
    print(f"   Step 1: 3² = {step1}")
    step2 = calc.power(4, 2)
    print(f"   Step 2: 4² = {step2}")
    step3 = calc.add(step1, step2)
    print(f"   Step 3: {step1} + {step2} = {step3}")
    step4 = calc.square_root(step3)
    print(f"   Step 4: √{step3} = {step4}")
    print(f"   Final Result: {step4}")
    
    print("\n4. Calculate: ((10 + 5) * 3) / 5")
    result = calc.divide(
        calc.multiply(
            calc.add(10, 5),
            3
        ),
        5
    )
    print(f"   One-liner Result: {result}")


def practical_examples() -> None:
    """
    Demonstrate practical real-world calculator usage.
    
    Shows realistic scenarios where you might use the calculator
    for everyday calculations.
    """
    print("\n" + "=" * 60)
    print("PRACTICAL EXAMPLES")
    print("=" * 60)
    
    calc = Calculator()
    
    # Calculate area of a circle: πr²
    print("\n1. Calculate Area of a Circle (radius = 5):")
    pi = 3.14159
    radius = 5
    area = calc.multiply(pi, calc.power(radius, 2))
    print(f"   Formula: π × r²")
    print(f"   Area = {pi} × {radius}² = {area:.2f} square units")
    
    # Calculate compound interest
    print("\n2. Simple Interest Calculation:")
    principal = 1000  # Initial amount
    rate = 0.05  # 5% interest rate
    time = 3  # 3 years
    interest = calc.multiply(calc.multiply(principal, rate), time)
    total = calc.add(principal, interest)
    print(f"   Principal: ${principal}")
    print(f"   Rate: {rate * 100}%")
    print(f"   Time: {time} years")
    print(f"   Interest: ${interest}")
    print(f"   Total: ${total}")
    
    # Calculate average
    print("\n3. Calculate Average of Test Scores:")
    scores = [85, 92, 78, 90, 88]
    total = scores[0]
    for score in scores[1:]:
        total = calc.add(total, score)
    average = calc.divide(total, len(scores))
    print(f"   Scores: {scores}")
    print(f"   Average: {average}")
    
    # Distance formula
    print("\n4. Calculate Distance Between Two Points:")
    x1, y1 = 3, 4
    x2, y2 = 7, 1
    dx = calc.subtract(x2, x1)
    dy = calc.subtract(y2, y1)
    dx_squared = calc.power(dx, 2)
    dy_squared = calc.power(dy, 2)
    distance = calc.square_root(calc.add(dx_squared, dy_squared))
    print(f"   Point 1: ({x1}, {y1})")
    print(f"   Point 2: ({x2}, {y2})")
    print(f"   Distance: {distance:.2f} units")


def main() -> None:
    """
    Main function to run all example demonstrations.
    
    Executes all example functions in sequence to provide
    a comprehensive demonstration of the calculator's capabilities.
    """
    print("\n")
    print("╔" + "=" * 58 + "╗")
    print("║" + " " * 10 + "SIMPLE CALCULATOR - USAGE EXAMPLES" + " " * 13 + "║")
    print("╚" + "=" * 58 + "╝")
    
    # Run all examples
    basic_operations_example()
    advanced_operations_example()
    error_handling_example()
    chained_operations_example()
    practical_examples()
    
    # Summary
    print("\n" + "=" * 60)
    print("SUMMARY")
    print("=" * 60)
    print("""
The Simple Calculator provides:
  ✓ Basic operations (add, subtract, multiply, divide)
  ✓ Advanced operations (power, square root)
  ✓ Robust error handling
  ✓ Type safety with type hints
  ✓ Comprehensive documentation
  ✓ Easy-to-chain operations

For more information, see README.md or check the docstrings:
  >>> from calculator import Calculator
  >>> help(Calculator)
    """)
    print("=" * 60)


if __name__ == "__main__":
    main()
