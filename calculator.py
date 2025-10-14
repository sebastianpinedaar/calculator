"""
Simple Calculator Module

This module provides a Calculator class with basic arithmetic operations.
"""


class Calculator:
    """A simple calculator class that performs basic arithmetic operations."""
    
    def add(self, a, b):
        """
        Add two numbers.
        
        Args:
            a: First number
            b: Second number
            
        Returns:
            The sum of a and b
        """
        return a + b
    
    def subtract(self, a, b):
        """
        Subtract b from a.
        
        Args:
            a: First number
            b: Second number
            
        Returns:
            The difference of a and b
        """
        return a - b
    
    def multiply(self, a, b):
        """
        Multiply two numbers.
        
        Args:
            a: First number
            b: Second number
            
        Returns:
            The product of a and b
        """
        return a * b
    
    def divide(self, a, b):
        """
        Divide a by b.
        
        Args:
            a: First number (numerator)
            b: Second number (denominator)
            
        Returns:
            The quotient of a and b
            
        Raises:
            ValueError: If b is zero
        """
        if b == 0:
            raise ValueError("Cannot divide by zero")
        return a / b
    
    def power(self, a, b):
        """
        Raise a to the power of b.
        
        Args:
            a: Base number
            b: Exponent
            
        Returns:
            a raised to the power of b
        """
        return a ** b
    
    def modulo(self, a, b):
        """
        Calculate the remainder of a divided by b.
        
        Args:
            a: First number (dividend)
            b: Second number (divisor)
            
        Returns:
            The remainder of a divided by b
            
        Raises:
            ValueError: If b is zero
        """
        if b == 0:
            raise ValueError("Cannot calculate modulo with zero divisor")
        return a % b


def main():
    """Main function to demonstrate calculator usage."""
    calc = Calculator()
    
    print("Simple Calculator Demo")
    print("=" * 50)
    
    # Demonstration of operations
    print(f"Addition: 10 + 5 = {calc.add(10, 5)}")
    print(f"Subtraction: 10 - 5 = {calc.subtract(10, 5)}")
    print(f"Multiplication: 10 * 5 = {calc.multiply(10, 5)}")
    print(f"Division: 10 / 5 = {calc.divide(10, 5)}")
    print(f"Power: 10 ^ 2 = {calc.power(10, 2)}")
    print(f"Modulo: 10 % 3 = {calc.modulo(10, 3)}")
    
    # Error handling demonstration
    print("\nError Handling:")
    try:
        calc.divide(10, 0)
    except ValueError as e:
        print(f"Division by zero error: {e}")
    
    try:
        calc.modulo(10, 0)
    except ValueError as e:
        print(f"Modulo by zero error: {e}")


if __name__ == "__main__":
    main()
