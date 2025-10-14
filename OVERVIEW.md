# Calculator Repository Overview

## Project Structure

```
calculator/
├── .gitignore              # Git ignore file for Python projects
├── README.md               # Main documentation
├── OVERVIEW.md            # This file - project overview
├── requirements.txt        # Python dependencies (none required)
├── calculator.py           # Main calculator implementation
├── calculator_cli.py       # Interactive command-line interface
├── test_calculator.py      # Unit tests for the calculator
└── examples.py            # Usage examples and demonstrations
```

## Files Description

### Core Files

1. **calculator.py**
   - Main Calculator class implementation
   - Supports 6 operations: add, subtract, multiply, divide, power, modulo
   - Includes proper error handling for division/modulo by zero
   - Well-documented with docstrings
   - Can be run standalone to see a demo

2. **test_calculator.py**
   - Comprehensive unit tests using Python's unittest framework
   - 8 test cases covering all operations
   - Tests edge cases, error conditions, and various number types
   - 100% test pass rate

3. **calculator_cli.py**
   - Interactive command-line interface
   - User-friendly menu system
   - Input validation
   - Error handling with helpful messages

4. **examples.py**
   - 6 different example scenarios
   - Demonstrates basic operations, decimals, negatives, chaining
   - Shows error handling in action
   - Includes real-world use case (bill splitting)

### Documentation Files

5. **README.md**
   - Complete usage guide
   - API documentation
   - Installation and running instructions
   - Code examples

6. **OVERVIEW.md**
   - Project structure explanation
   - Quick start guide
   - Development information

7. **requirements.txt**
   - Python dependencies (none for basic usage)
   - Optional dev dependencies commented

8. **.gitignore**
   - Standard Python gitignore
   - Excludes __pycache__, virtual environments, IDE files

## Quick Start

### Running the Calculator

```bash
# Demo mode
python calculator.py

# Interactive mode
python calculator_cli.py

# View examples
python examples.py

# Run tests
python test_calculator.py -v
```

### Using as a Module

```python
from calculator import Calculator

calc = Calculator()
result = calc.add(10, 5)  # Returns 15
```

## Features

✅ Six arithmetic operations (add, subtract, multiply, divide, power, modulo)
✅ Support for integers, floats, and negative numbers
✅ Proper error handling for division/modulo by zero
✅ Comprehensive unit tests (8 test cases, all passing)
✅ Interactive CLI mode
✅ Well-documented code with docstrings
✅ Usage examples
✅ No external dependencies required

## Testing

All tests pass successfully:
- Test addition (including decimals)
- Test subtraction (including negatives)
- Test multiplication
- Test division (including error cases)
- Test power operations
- Test modulo operations
- Error handling for zero division
- Error handling for zero modulo

```bash
$ python test_calculator.py -v
test_add ... ok
test_divide ... ok
test_divide_by_zero ... ok
test_modulo ... ok
test_modulo_by_zero ... ok
test_multiply ... ok
test_power ... ok
test_subtract ... ok

Ran 8 tests in 0.000s
OK
```

## Development

### Requirements
- Python 3.6 or higher
- No external dependencies for core functionality

### Code Quality
- Clear, readable code following Python best practices
- Comprehensive docstrings for all classes and methods
- Input validation and error handling
- Unit test coverage for all functionality

## License

Educational project - free to use and modify.
