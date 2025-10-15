"""
Unit tests for the Calculator module.

This test module provides comprehensive test coverage for all Calculator class
methods, including normal operation tests, edge cases, and error handling scenarios.
"""

import unittest
import math
from calculator import Calculator


class TestCalculator(unittest.TestCase):
    """
    Test suite for the Calculator class.
    
    This class contains unit tests for all arithmetic operations provided by
    the Calculator class, including positive test cases, edge cases, and
    exception handling scenarios.
    """
    
    def setUp(self) -> None:
        """
        Set up test fixtures before each test method.
        
        Creates a fresh Calculator instance for each test to ensure test isolation.
        """
        self.calc = Calculator()
    
    # Addition Tests
    def test_add_positive_numbers(self) -> None:
        """Test addition of two positive numbers."""
        self.assertEqual(self.calc.add(5, 3), 8.0)
        self.assertEqual(self.calc.add(10, 20), 30.0)
        self.assertEqual(self.calc.add(1.5, 2.5), 4.0)
    
    def test_add_negative_numbers(self) -> None:
        """Test addition with negative numbers."""
        self.assertEqual(self.calc.add(-5, -3), -8.0)
        self.assertEqual(self.calc.add(-10, 5), -5.0)
        self.assertEqual(self.calc.add(10, -3), 7.0)
    
    def test_add_zero(self) -> None:
        """Test addition with zero."""
        self.assertEqual(self.calc.add(0, 0), 0.0)
        self.assertEqual(self.calc.add(5, 0), 5.0)
        self.assertEqual(self.calc.add(0, 5), 5.0)
    
    def test_add_floats(self) -> None:
        """Test addition of floating point numbers."""
        self.assertAlmostEqual(self.calc.add(0.1, 0.2), 0.3, places=10)
        self.assertEqual(self.calc.add(1.5, 2.7), 4.2)
    
    def test_add_invalid_type(self) -> None:
        """Test addition with invalid argument types."""
        with self.assertRaises(TypeError):
            self.calc.add("5", 3)
        with self.assertRaises(TypeError):
            self.calc.add(5, "3")
        with self.assertRaises(TypeError):
            self.calc.add(None, 5)
    
    # Subtraction Tests
    def test_subtract_positive_numbers(self) -> None:
        """Test subtraction of positive numbers."""
        self.assertEqual(self.calc.subtract(10, 3), 7.0)
        self.assertEqual(self.calc.subtract(20, 5), 15.0)
        self.assertEqual(self.calc.subtract(5.5, 2.5), 3.0)
    
    def test_subtract_negative_numbers(self) -> None:
        """Test subtraction with negative numbers."""
        self.assertEqual(self.calc.subtract(-5, -3), -2.0)
        self.assertEqual(self.calc.subtract(-10, 5), -15.0)
        self.assertEqual(self.calc.subtract(10, -3), 13.0)
    
    def test_subtract_zero(self) -> None:
        """Test subtraction with zero."""
        self.assertEqual(self.calc.subtract(0, 0), 0.0)
        self.assertEqual(self.calc.subtract(5, 0), 5.0)
        self.assertEqual(self.calc.subtract(0, 5), -5.0)
    
    def test_subtract_result_negative(self) -> None:
        """Test subtraction resulting in negative number."""
        self.assertEqual(self.calc.subtract(3, 10), -7.0)
        self.assertEqual(self.calc.subtract(5, 8), -3.0)
    
    def test_subtract_invalid_type(self) -> None:
        """Test subtraction with invalid argument types."""
        with self.assertRaises(TypeError):
            self.calc.subtract("10", 3)
        with self.assertRaises(TypeError):
            self.calc.subtract(10, [3])
    
    # Multiplication Tests
    def test_multiply_positive_numbers(self) -> None:
        """Test multiplication of positive numbers."""
        self.assertEqual(self.calc.multiply(4, 5), 20.0)
        self.assertEqual(self.calc.multiply(3, 7), 21.0)
        self.assertEqual(self.calc.multiply(2.5, 4), 10.0)
    
    def test_multiply_negative_numbers(self) -> None:
        """Test multiplication with negative numbers."""
        self.assertEqual(self.calc.multiply(-3, 7), -21.0)
        self.assertEqual(self.calc.multiply(-4, -5), 20.0)
        self.assertEqual(self.calc.multiply(6, -2), -12.0)
    
    def test_multiply_by_zero(self) -> None:
        """Test multiplication by zero."""
        self.assertEqual(self.calc.multiply(0, 5), 0.0)
        self.assertEqual(self.calc.multiply(5, 0), 0.0)
        self.assertEqual(self.calc.multiply(0, 0), 0.0)
    
    def test_multiply_by_one(self) -> None:
        """Test multiplication by one (identity)."""
        self.assertEqual(self.calc.multiply(5, 1), 5.0)
        self.assertEqual(self.calc.multiply(1, 5), 5.0)
    
    def test_multiply_invalid_type(self) -> None:
        """Test multiplication with invalid argument types."""
        with self.assertRaises(TypeError):
            self.calc.multiply("4", 5)
        with self.assertRaises(TypeError):
            self.calc.multiply(4, {"value": 5})
    
    # Division Tests
    def test_divide_positive_numbers(self) -> None:
        """Test division of positive numbers."""
        self.assertEqual(self.calc.divide(10, 2), 5.0)
        self.assertEqual(self.calc.divide(15, 3), 5.0)
        self.assertEqual(self.calc.divide(7, 2), 3.5)
    
    def test_divide_negative_numbers(self) -> None:
        """Test division with negative numbers."""
        self.assertEqual(self.calc.divide(-10, 2), -5.0)
        self.assertEqual(self.calc.divide(10, -2), -5.0)
        self.assertEqual(self.calc.divide(-10, -2), 5.0)
    
    def test_divide_zero_numerator(self) -> None:
        """Test division with zero as numerator."""
        self.assertEqual(self.calc.divide(0, 5), 0.0)
        self.assertEqual(self.calc.divide(0, 10), 0.0)
    
    def test_divide_by_zero(self) -> None:
        """Test division by zero raises ZeroDivisionError."""
        with self.assertRaises(ZeroDivisionError):
            self.calc.divide(10, 0)
        with self.assertRaises(ZeroDivisionError):
            self.calc.divide(0, 0)
    
    def test_divide_result_float(self) -> None:
        """Test division resulting in float."""
        self.assertEqual(self.calc.divide(5, 2), 2.5)
        self.assertEqual(self.calc.divide(1, 3), 1/3)
    
    def test_divide_invalid_type(self) -> None:
        """Test division with invalid argument types."""
        with self.assertRaises(TypeError):
            self.calc.divide("10", 2)
        with self.assertRaises(TypeError):
            self.calc.divide(10, None)
    
    # Power Tests
    def test_power_positive_exponent(self) -> None:
        """Test power with positive exponent."""
        self.assertEqual(self.calc.power(2, 3), 8.0)
        self.assertEqual(self.calc.power(5, 2), 25.0)
        self.assertEqual(self.calc.power(3, 4), 81.0)
    
    def test_power_zero_exponent(self) -> None:
        """Test power with zero exponent (should return 1)."""
        self.assertEqual(self.calc.power(5, 0), 1.0)
        self.assertEqual(self.calc.power(10, 0), 1.0)
        self.assertEqual(self.calc.power(0, 0), 1.0)  # Mathematically debated but Python returns 1
    
    def test_power_negative_exponent(self) -> None:
        """Test power with negative exponent."""
        self.assertEqual(self.calc.power(2, -1), 0.5)
        self.assertEqual(self.calc.power(10, -2), 0.01)
    
    def test_power_fractional_exponent(self) -> None:
        """Test power with fractional exponent (roots)."""
        self.assertEqual(self.calc.power(4, 0.5), 2.0)
        self.assertEqual(self.calc.power(27, 1/3), 3.0)
    
    def test_power_negative_base_fractional_exponent(self) -> None:
        """Test power with negative base and fractional exponent raises ValueError."""
        with self.assertRaises(ValueError):
            self.calc.power(-4, 0.5)
    
    def test_power_invalid_type(self) -> None:
        """Test power with invalid argument types."""
        with self.assertRaises(TypeError):
            self.calc.power("2", 3)
        with self.assertRaises(TypeError):
            self.calc.power(2, [3])
    
    # Square Root Tests
    def test_square_root_positive_numbers(self) -> None:
        """Test square root of positive numbers."""
        self.assertEqual(self.calc.square_root(16), 4.0)
        self.assertEqual(self.calc.square_root(25), 5.0)
        self.assertEqual(self.calc.square_root(4), 2.0)
    
    def test_square_root_zero(self) -> None:
        """Test square root of zero."""
        self.assertEqual(self.calc.square_root(0), 0.0)
    
    def test_square_root_decimal(self) -> None:
        """Test square root of decimal numbers."""
        self.assertAlmostEqual(self.calc.square_root(2), math.sqrt(2), places=10)
        self.assertEqual(self.calc.square_root(0.25), 0.5)
    
    def test_square_root_negative_number(self) -> None:
        """Test square root of negative number raises ValueError."""
        with self.assertRaises(ValueError):
            self.calc.square_root(-4)
        with self.assertRaises(ValueError):
            self.calc.square_root(-1)
    
    def test_square_root_invalid_type(self) -> None:
        """Test square root with invalid argument type."""
        with self.assertRaises(TypeError):
            self.calc.square_root("16")
        with self.assertRaises(TypeError):
            self.calc.square_root(None)
    
    # Edge Cases and Integration Tests
    def test_chained_operations(self) -> None:
        """Test chaining multiple operations together."""
        # (5 + 3) * 2 = 16
        result = self.calc.multiply(self.calc.add(5, 3), 2)
        self.assertEqual(result, 16.0)
        
        # (10 - 2) / 4 = 2
        result = self.calc.divide(self.calc.subtract(10, 2), 4)
        self.assertEqual(result, 2.0)
    
    def test_large_numbers(self) -> None:
        """Test operations with large numbers."""
        self.assertEqual(self.calc.add(1000000, 2000000), 3000000.0)
        self.assertEqual(self.calc.multiply(1000, 1000), 1000000.0)
    
    def test_very_small_numbers(self) -> None:
        """Test operations with very small numbers."""
        self.assertAlmostEqual(self.calc.add(0.0001, 0.0002), 0.0003, places=10)
        self.assertAlmostEqual(self.calc.multiply(0.001, 0.001), 0.000001, places=10)


class TestCalculatorDoctest(unittest.TestCase):
    """
    Test suite for running doctests in the calculator module.
    
    This class ensures that all docstring examples in the Calculator class
    execute correctly and produce the expected outputs.
    """
    
    def test_doctests(self) -> None:
        """Run all doctests in the calculator module."""
        import doctest
        import calculator
        
        results = doctest.testmod(calculator, verbose=False)
        self.assertEqual(results.failed, 0, 
                        f"Doctest failures: {results.failed} out of {results.attempted}")


if __name__ == "__main__":
    # Run all tests with verbose output
    unittest.main(verbosity=2)
