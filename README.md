# Simple Calculator

A comprehensive Python calculator implementation with full type hints, detailed docstrings, robust error handling, and extensive test coverage.

## Features

- **Basic Arithmetic Operations**
  - Addition
  - Subtraction
  - Multiplication
  - Division (with zero-division protection)
  
- **Advanced Operations**
  - Power/Exponentiation
  - Square Root

- **Robust Error Handling**
  - All exceptions handled internally within methods
  - Clear, descriptive error messages
  - Type validation for all inputs
  - Protection against mathematical errors (division by zero, negative square roots, etc.)

- **Professional Code Quality**
  - Full type hints on all methods
  - Comprehensive docstrings with examples
  - Follows Python best practices
  - Extensive test coverage

## Installation

No external dependencies required! This calculator uses only Python standard library.

```bash
# Clone or copy the repository
cd simple-calculator

# Run the calculator demo
python calculator.py
```

## Usage

### Basic Usage

```python
from calculator import Calculator

# Create a calculator instance
calc = Calculator()

# Perform operations
result = calc.add(5, 3)        # 8.0
result = calc.subtract(10, 4)  # 6.0
result = calc.multiply(3, 7)   # 21.0
result = calc.divide(15, 3)    # 5.0
result = calc.power(2, 3)      # 8.0
result = calc.square_root(16)  # 4.0
```

### Error Handling

The calculator handles errors internally, so you don't need to validate inputs manually:

```python
calc = Calculator()

# Division by zero is handled
try:
    result = calc.divide(10, 0)
except ZeroDivisionError as e:
    print(f"Error: {e}")  # "Division failed: Cannot divide by zero"

# Invalid types are caught
try:
    result = calc.add("5", 3)
except TypeError as e:
    print(f"Error: {e}")  # "Addition failed: Arguments must be numeric types..."

# Invalid mathematical operations are prevented
try:
    result = calc.square_root(-4)
except ValueError as e:
    print(f"Error: {e}")  # "Square root operation failed: Cannot calculate square root of negative number"
```

### Chaining Operations

```python
calc = Calculator()

# Calculate (5 + 3) * 2
result = calc.multiply(calc.add(5, 3), 2)  # 16.0

# Calculate (10 - 2) / 4
result = calc.divide(calc.subtract(10, 2), 4)  # 2.0

# Calculate √(16 + 9)
result = calc.square_root(calc.add(16, 9))  # 5.0
```

## API Reference

### Calculator Class

#### `__init__(self) -> None`
Initialize a new Calculator instance.

#### `add(self, a: float, b: float) -> float`
Add two numbers together.

**Parameters:**
- `a` (float): First number
- `b` (float): Second number

**Returns:** Sum of a and b as float

**Raises:**
- `TypeError`: If arguments are not numeric
- `ValueError`: If arguments are NaN

**Example:**
```python
>>> calc.add(2, 3)
5.0
```

#### `subtract(self, a: float, b: float) -> float`
Subtract the second number from the first.

**Parameters:**
- `a` (float): Number to subtract from (minuend)
- `b` (float): Number to subtract (subtrahend)

**Returns:** Difference of a minus b as float

**Raises:**
- `TypeError`: If arguments are not numeric
- `ValueError`: If arguments are NaN

**Example:**
```python
>>> calc.subtract(10, 3)
7.0
```

#### `multiply(self, a: float, b: float) -> float`
Multiply two numbers together.

**Parameters:**
- `a` (float): First number (multiplicand)
- `b` (float): Second number (multiplier)

**Returns:** Product of a and b as float

**Raises:**
- `TypeError`: If arguments are not numeric
- `ValueError`: If arguments are NaN

**Example:**
```python
>>> calc.multiply(4, 5)
20.0
```

#### `divide(self, a: float, b: float) -> float`
Divide the first number by the second.

**Parameters:**
- `a` (float): Dividend
- `b` (float): Divisor (cannot be zero)

**Returns:** Quotient of a divided by b as float

**Raises:**
- `TypeError`: If arguments are not numeric
- `ValueError`: If arguments are NaN
- `ZeroDivisionError`: If divisor is zero

**Example:**
```python
>>> calc.divide(10, 2)
5.0
```

#### `power(self, base: float, exponent: float) -> float`
Raise a number to the power of another.

**Parameters:**
- `base` (float): Base number
- `exponent` (float): Exponent

**Returns:** Result of base raised to exponent as float

**Raises:**
- `TypeError`: If arguments are not numeric
- `ValueError`: If arguments are NaN or negative base with fractional exponent

**Example:**
```python
>>> calc.power(2, 3)
8.0
```

#### `square_root(self, n: float) -> float`
Calculate the square root of a number.

**Parameters:**
- `n` (float): Number to calculate square root of (must be non-negative)

**Returns:** Square root of n as float

**Raises:**
- `TypeError`: If argument is not numeric
- `ValueError`: If argument is NaN or negative

**Example:**
```python
>>> calc.square_root(16)
4.0
```

## Testing

The project includes comprehensive unit tests covering:
- All arithmetic operations
- Edge cases (zero, negative numbers, decimals)
- Error handling scenarios
- Doctest examples
- Integration tests with chained operations

### Run Tests

```bash
# Run all unit tests
python test_calculator.py

# Run tests with verbose output
python test_calculator.py -v

# Run specific test class
python -m unittest test_calculator.TestCalculator

# Run specific test method
python -m unittest test_calculator.TestCalculator.test_add_positive_numbers
```

### Test Coverage

The test suite includes:
- 50+ unit tests
- All docstring examples validated via doctest
- 100% method coverage
- Edge case testing
- Error condition testing

## Design Principles

This calculator implementation follows these key design principles:

1. **Type Safety**: All methods include type hints for parameters and return values
2. **Comprehensive Documentation**: Every method has detailed docstrings with examples
3. **Internal Error Handling**: Exceptions are handled within methods, not by callers
4. **Doctest Examples**: All docstrings include concrete usage examples
5. **Professional Standards**: Code follows PEP 8 and Python best practices

## Requirements

- Python 3.6 or higher (for type hints)
- No external dependencies

## Project Structure

```
simple-calculator/
├── calculator.py          # Main calculator implementation
├── test_calculator.py     # Comprehensive unit tests
└── README.md             # This file
```

## Examples

### Demo Script

Run the included demo to see all calculator features:

```bash
python calculator.py
```

This will output:

```
Simple Calculator Demo
==================================================

Addition:
5 + 3 = 8.0
10.5 + 4.5 = 15.0
-5 + 3 = -2.0

Subtraction:
10 - 3 = 7.0
5.5 - 2.5 = 3.0
3 - 10 = -7.0

Multiplication:
4 × 5 = 20.0
2.5 × 4 = 10.0
-3 × 7 = -21.0

Division:
10 ÷ 2 = 5.0
15 ÷ 3 = 5.0
7 ÷ 2 = 3.5

Power:
2³ = 8.0
5² = 25.0
10⁰ = 1.0

Square Root:
√16 = 4.0
√25 = 5.0
√2 = 1.4142135623730951

Error Handling Examples:
Division by zero caught: Division failed: Cannot divide by zero
Invalid square root caught: Square root operation failed: Cannot calculate square root of negative number

==================================================
Calculator demo completed successfully!
```

## License

This is a demonstration project. Feel free to use and modify as needed.

## Contributing

This is a simple educational project, but suggestions for improvements are welcome!

## Author

Created as a demonstration of Python best practices including:
- Type hints
- Comprehensive documentation
- Internal error handling
- Doctest examples
