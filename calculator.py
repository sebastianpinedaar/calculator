"""
Simple Calculator Module

This module provides a Calculator class that performs basic arithmetic operations
including addition, subtraction, multiplication, and division with proper error
handling and type safety.
"""


class Calculator:
    """
    A simple calculator class that performs basic arithmetic operations.
    
    This calculator supports addition, subtraction, multiplication, and division
    operations on numeric values (integers and floats). All methods include proper
    error handling to manage exceptional conditions like division by zero or invalid
    input types.
    
    Examples:
        >>> calc = Calculator()
        >>> calc.add(5, 3)
        8.0
        >>> calc.subtract(10, 4)
        6.0
        >>> calc.multiply(3, 7)
        21.0
        >>> calc.divide(15, 3)
        5.0
    """
    
    def __init__(self) -> None:
        """
        Initialize a new Calculator instance.
        
        Creates a calculator object ready to perform arithmetic operations.
        No parameters are required for initialization.
        
        Examples:
            >>> calc = Calculator()
            >>> isinstance(calc, Calculator)
            True
        """
        pass
    
    def add(self, a: float, b: float) -> float:
        """
        Add two numbers together and return their sum.
        
        This method performs addition of two numeric values (integers or floats)
        and returns the result as a float. The method handles type validation
        internally and raises appropriate exceptions for invalid inputs.
        
        Args:
            a (float): The first number to add. Can be an integer or float.
            b (float): The second number to add. Can be an integer or float.
        
        Returns:
            float: The sum of a and b.
        
        Raises:
            TypeError: If either argument is not a numeric type (int or float).
            ValueError: If either argument is NaN (Not a Number).
        
        Examples:
            >>> calculator = Calculator()
            >>> calculator.add(2, 3)
            5.0
            >>> calculator.add(10.5, 4.5)
            15.0
            >>> calculator.add(-5, 3)
            -2.0
            >>> calculator.add(0, 0)
            0.0
        """
        try:
            # Validate input types
            if not isinstance(a, (int, float)) or not isinstance(b, (int, float)):
                raise TypeError(f"Arguments must be numeric types. Got {type(a).__name__} and {type(b).__name__}")
            
            # Check for NaN values
            if a != a or b != b:  # NaN check
                raise ValueError("Arguments cannot be NaN")
            
            return float(a + b)
        except TypeError as e:
            raise TypeError(f"Addition failed: {str(e)}")
        except Exception as e:
            raise ValueError(f"Addition failed: {str(e)}")
    
    def subtract(self, a: float, b: float) -> float:
        """
        Subtract the second number from the first and return the difference.
        
        This method performs subtraction where the second parameter is subtracted
        from the first parameter (a - b). The method handles type validation
        internally and raises appropriate exceptions for invalid inputs.
        
        Args:
            a (float): The number from which to subtract (minuend). Can be an integer or float.
            b (float): The number to subtract (subtrahend). Can be an integer or float.
        
        Returns:
            float: The difference of a minus b.
        
        Raises:
            TypeError: If either argument is not a numeric type (int or float).
            ValueError: If either argument is NaN (Not a Number).
        
        Examples:
            >>> calculator = Calculator()
            >>> calculator.subtract(10, 3)
            7.0
            >>> calculator.subtract(5.5, 2.5)
            3.0
            >>> calculator.subtract(3, 10)
            -7.0
            >>> calculator.subtract(0, 5)
            -5.0
        """
        try:
            # Validate input types
            if not isinstance(a, (int, float)) or not isinstance(b, (int, float)):
                raise TypeError(f"Arguments must be numeric types. Got {type(a).__name__} and {type(b).__name__}")
            
            # Check for NaN values
            if a != a or b != b:  # NaN check
                raise ValueError("Arguments cannot be NaN")
            
            return float(a - b)
        except TypeError as e:
            raise TypeError(f"Subtraction failed: {str(e)}")
        except Exception as e:
            raise ValueError(f"Subtraction failed: {str(e)}")
    
    def multiply(self, a: float, b: float) -> float:
        """
        Multiply two numbers together and return their product.
        
        This method performs multiplication of two numeric values (integers or floats)
        and returns the result as a float. The method handles type validation
        internally and raises appropriate exceptions for invalid inputs.
        
        Args:
            a (float): The first number to multiply (multiplicand). Can be an integer or float.
            b (float): The second number to multiply (multiplier). Can be an integer or float.
        
        Returns:
            float: The product of a and b.
        
        Raises:
            TypeError: If either argument is not a numeric type (int or float).
            ValueError: If either argument is NaN (Not a Number).
        
        Examples:
            >>> calculator = Calculator()
            >>> calculator.multiply(4, 5)
            20.0
            >>> calculator.multiply(2.5, 4)
            10.0
            >>> calculator.multiply(-3, 7)
            -21.0
            >>> calculator.multiply(0, 100)
            0.0
        """
        try:
            # Validate input types
            if not isinstance(a, (int, float)) or not isinstance(b, (int, float)):
                raise TypeError(f"Arguments must be numeric types. Got {type(a).__name__} and {type(b).__name__}")
            
            # Check for NaN values
            if a != a or b != b:  # NaN check
                raise ValueError("Arguments cannot be NaN")
            
            return float(a * b)
        except TypeError as e:
            raise TypeError(f"Multiplication failed: {str(e)}")
        except Exception as e:
            raise ValueError(f"Multiplication failed: {str(e)}")
    
    def divide(self, a: float, b: float) -> float:
        """
        Divide the first number by the second and return the quotient.
        
        This method performs division where the first parameter is divided by the
        second parameter (a / b). The method handles type validation and division
        by zero internally, raising appropriate exceptions for invalid inputs or
        mathematical errors.
        
        Args:
            a (float): The dividend (number to be divided). Can be an integer or float.
            b (float): The divisor (number to divide by). Can be an integer or float, but cannot be zero.
        
        Returns:
            float: The quotient of a divided by b.
        
        Raises:
            TypeError: If either argument is not a numeric type (int or float).
            ValueError: If either argument is NaN (Not a Number).
            ZeroDivisionError: If the divisor (b) is zero, as division by zero is undefined.
        
        Examples:
            >>> calculator = Calculator()
            >>> calculator.divide(10, 2)
            5.0
            >>> calculator.divide(15, 3)
            5.0
            >>> calculator.divide(7, 2)
            3.5
            >>> calculator.divide(0, 5)
            0.0
        """
        try:
            # Validate input types
            if not isinstance(a, (int, float)) or not isinstance(b, (int, float)):
                raise TypeError(f"Arguments must be numeric types. Got {type(a).__name__} and {type(b).__name__}")
            
            # Check for NaN values
            if a != a or b != b:  # NaN check
                raise ValueError("Arguments cannot be NaN")
            
            # Check for division by zero
            if b == 0:
                raise ZeroDivisionError("Cannot divide by zero")
            
            return float(a / b)
        except ZeroDivisionError as e:
            raise ZeroDivisionError(f"Division failed: {str(e)}")
        except TypeError as e:
            raise TypeError(f"Division failed: {str(e)}")
        except Exception as e:
            raise ValueError(f"Division failed: {str(e)}")
    
    def power(self, base: float, exponent: float) -> float:
        """
        Raise a number to the power of another number.
        
        This method calculates base raised to the exponent power (base ** exponent).
        It supports both positive and negative exponents, as well as fractional
        exponents for root calculations. The method handles type validation
        internally and raises appropriate exceptions for invalid inputs.
        
        Args:
            base (float): The base number. Can be an integer or float.
            exponent (float): The exponent to raise the base to. Can be an integer or float.
        
        Returns:
            float: The result of base raised to the exponent power.
        
        Raises:
            TypeError: If either argument is not a numeric type (int or float).
            ValueError: If either argument is NaN, or if attempting to raise a negative
                       number to a fractional power (would result in complex number).
        
        Examples:
            >>> calculator = Calculator()
            >>> calculator.power(2, 3)
            8.0
            >>> calculator.power(5, 2)
            25.0
            >>> calculator.power(10, 0)
            1.0
            >>> calculator.power(4, 0.5)
            2.0
        """
        try:
            # Validate input types
            if not isinstance(base, (int, float)) or not isinstance(exponent, (int, float)):
                raise TypeError(f"Arguments must be numeric types. Got {type(base).__name__} and {type(exponent).__name__}")
            
            # Check for NaN values
            if base != base or exponent != exponent:  # NaN check
                raise ValueError("Arguments cannot be NaN")
            
            # Check for negative base with fractional exponent (would result in complex number)
            if base < 0 and not float(exponent).is_integer():
                raise ValueError("Cannot raise negative number to fractional power")
            
            return float(base ** exponent)
        except TypeError as e:
            raise TypeError(f"Power operation failed: {str(e)}")
        except ValueError as e:
            raise ValueError(f"Power operation failed: {str(e)}")
        except Exception as e:
            raise ValueError(f"Power operation failed: {str(e)}")
    
    def square_root(self, n: float) -> float:
        """
        Calculate the square root of a number.
        
        This method computes the square root of a non-negative number using the
        power operation (n ** 0.5). The method handles type validation and checks
        for negative inputs internally, raising appropriate exceptions for invalid inputs.
        
        Args:
            n (float): The number to calculate the square root of. Must be non-negative.
                      Can be an integer or float.
        
        Returns:
            float: The square root of n.
        
        Raises:
            TypeError: If the argument is not a numeric type (int or float).
            ValueError: If the argument is NaN or negative (square root of negative
                       numbers would result in complex numbers).
        
        Examples:
            >>> calculator = Calculator()
            >>> calculator.square_root(16)
            4.0
            >>> calculator.square_root(25)
            5.0
            >>> calculator.square_root(2)
            1.4142135623730951
            >>> calculator.square_root(0)
            0.0
        """
        try:
            # Validate input type
            if not isinstance(n, (int, float)):
                raise TypeError(f"Argument must be a numeric type. Got {type(n).__name__}")
            
            # Check for NaN values
            if n != n:  # NaN check
                raise ValueError("Argument cannot be NaN")
            
            # Check for negative numbers
            if n < 0:
                raise ValueError("Cannot calculate square root of negative number")
            
            return float(n ** 0.5)
        except TypeError as e:
            raise TypeError(f"Square root operation failed: {str(e)}")
        except ValueError as e:
            raise ValueError(f"Square root operation failed: {str(e)}")
        except Exception as e:
            raise ValueError(f"Square root operation failed: {str(e)}")


def main() -> None:
    """
    Demonstrate the calculator functionality with example operations.
    
    This function creates a Calculator instance and performs various arithmetic
    operations to showcase the calculator's capabilities. It prints the results
    of each operation to the console.
    """
    calc = Calculator()
    
    print("Simple Calculator Demo")
    print("=" * 50)
    
    # Addition examples
    print("\nAddition:")
    print(f"5 + 3 = {calc.add(5, 3)}")
    print(f"10.5 + 4.5 = {calc.add(10.5, 4.5)}")
    print(f"-5 + 3 = {calc.add(-5, 3)}")
    
    # Subtraction examples
    print("\nSubtraction:")
    print(f"10 - 3 = {calc.subtract(10, 3)}")
    print(f"5.5 - 2.5 = {calc.subtract(5.5, 2.5)}")
    print(f"3 - 10 = {calc.subtract(3, 10)}")
    
    # Multiplication examples
    print("\nMultiplication:")
    print(f"4 × 5 = {calc.multiply(4, 5)}")
    print(f"2.5 × 4 = {calc.multiply(2.5, 4)}")
    print(f"-3 × 7 = {calc.multiply(-3, 7)}")
    
    # Division examples
    print("\nDivision:")
    print(f"10 ÷ 2 = {calc.divide(10, 2)}")
    print(f"15 ÷ 3 = {calc.divide(15, 3)}")
    print(f"7 ÷ 2 = {calc.divide(7, 2)}")
    
    # Power examples
    print("\nPower:")
    print(f"2³ = {calc.power(2, 3)}")
    print(f"5² = {calc.power(5, 2)}")
    print(f"10⁰ = {calc.power(10, 0)}")
    
    # Square root examples
    print("\nSquare Root:")
    print(f"√16 = {calc.square_root(16)}")
    print(f"√25 = {calc.square_root(25)}")
    print(f"√2 = {calc.square_root(2)}")
    
    # Error handling demonstration
    print("\nError Handling Examples:")
    try:
        calc.divide(10, 0)
    except ZeroDivisionError as e:
        print(f"Division by zero caught: {e}")
    
    try:
        calc.square_root(-4)
    except ValueError as e:
        print(f"Invalid square root caught: {e}")
    
    print("\n" + "=" * 50)
    print("Calculator demo completed successfully!")


if __name__ == "__main__":
    main()
