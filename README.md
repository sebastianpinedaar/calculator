# Simple Calculator

A simple calculator implementation in Python that provides basic arithmetic operations.

## Features

The calculator supports the following operations:

- **Addition**: Add two numbers
- **Subtraction**: Subtract one number from another
- **Multiplication**: Multiply two numbers
- **Division**: Divide one number by another (with zero-division error handling)
- **Power**: Raise a number to a power
- **Modulo**: Calculate the remainder of division (with zero-divisor error handling)

## Usage

### Basic Usage

```python
from calculator import Calculator

calc = Calculator()

# Addition
result = calc.add(10, 5)  # Returns 15

# Subtraction
result = calc.subtract(10, 5)  # Returns 5

# Multiplication
result = calc.multiply(10, 5)  # Returns 50

# Division
result = calc.divide(10, 5)  # Returns 2.0

# Power
result = calc.power(2, 3)  # Returns 8

# Modulo
result = calc.modulo(10, 3)  # Returns 1
```

### Running the Demo

To see the calculator in action:

```bash
python calculator.py
```

### Running Tests

To run the unit tests:

```bash
python test_calculator.py
```

Or with verbose output:

```bash
python test_calculator.py -v
```

## Error Handling

The calculator includes proper error handling:

- **Division by zero**: Raises `ValueError` with message "Cannot divide by zero"
- **Modulo by zero**: Raises `ValueError` with message "Cannot calculate modulo with zero divisor"

## Examples

```python
from calculator import Calculator

calc = Calculator()

# Basic operations
print(calc.add(15, 7))        # Output: 22
print(calc.subtract(15, 7))   # Output: 8
print(calc.multiply(15, 7))   # Output: 105
print(calc.divide(15, 3))     # Output: 5.0
print(calc.power(2, 10))      # Output: 1024
print(calc.modulo(15, 7))     # Output: 1

# Working with decimals
print(calc.add(0.1, 0.2))     # Output: 0.30000000000000004
print(calc.divide(1, 3))      # Output: 0.3333333333333333

# Error handling
try:
    calc.divide(10, 0)
except ValueError as e:
    print(f"Error: {e}")      # Output: Error: Cannot divide by zero
```

## Requirements

- Python 3.6 or higher
- No external dependencies required

## License

This is a simple educational project. Feel free to use and modify as needed.
