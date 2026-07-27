import unittest
import math
from engine import CalculatorEngine, CalculatorError

class TestCalculatorEngine(unittest.TestCase):
    """Test cases for calculator engine"""
    
    def setUp(self):
        """Set up test fixtures"""
        self.engine = CalculatorEngine()
    
    def test_basic_arithmetic(self):
        """Test basic arithmetic operations"""
        # Addition
        self.assertAlmostEqual(self.engine.evaluate("2 + 3"), 5.0)
        self.assertAlmostEqual(self.engine.evaluate("10.5 + 2.5"), 13.0)
        
        # Subtraction
        self.assertAlmostEqual(self.engine.evaluate("10 - 3"), 7.0)
        self.assertAlmostEqual(self.engine.evaluate("5.5 - 2.5"), 3.0)
        
        # Multiplication
        self.assertAlmostEqual(self.engine.evaluate("4 * 5"), 20.0)
        self.assertAlmostEqual(self.engine.evaluate("2.5 * 4"), 10.0)
        
        # Division
        self.assertAlmostEqual(self.engine.evaluate("10 / 2"), 5.0)
        self.assertAlmostEqual(self.engine.evaluate("7.5 / 2.5"), 3.0)
    
    def test_operator_precedence(self):
        """Test operator precedence"""
        self.assertAlmostEqual(self.engine.evaluate("2 + 3 * 4"), 14.0)
        self.assertAlmostEqual(self.engine.evaluate("2 * 3 + 4"), 10.0)
        self.assertAlmostEqual(self.engine.evaluate("10 - 2 * 3"), 4.0)
        self.assertAlmostEqual(self.engine.evaluate("10 / 2 + 3"), 8.0)
    
    def test_parentheses(self):
        """Test parentheses handling"""
        self.assertAlmostEqual(self.engine.evaluate("(2 + 3) * 4"), 20.0)
        self.assertAlmostEqual(self.engine.evaluate("2 * (3 + 4)"), 14.0)
        self.assertAlmostEqual(self.engine.evaluate("(10 - 2) / (3 + 1)"), 2.0)
        self.assertAlmostEqual(self.engine.evaluate("((2 + 3) * 4) - 5"), 15.0)
    
    def test_unary_operators(self):
        """Test unary operators"""
        self.assertAlmostEqual(self.engine.evaluate("-5"), -5.0)
        self.assertAlmostEqual(self.engine.evaluate("+5"), 5.0)
        self.assertAlmostEqual(self.engine.evaluate("-(2 + 3)"), -5.0)
        self.assertAlmostEqual(self.engine.evaluate("5 + (-3)"), 2.0)
    
    def test_power_operations(self):
        """Test power operations"""
        self.assertAlmostEqual(self.engine.evaluate("2^3"), 8.0)
        self.assertAlmostEqual(self.engine.evaluate("4^2"), 16.0)
        self.assertAlmostEqual(self.engine.evaluate("9^0.5"), 3.0)
        self.assertAlmostEqual(self.engine.evaluate("8^(1/3)"), 2.0, places=5)
    
    def test_percentage(self):
        """Test percentage calculations"""
        self.assertAlmostEqual(self.engine.evaluate("50%"), 0.5)
        self.assertAlmostEqual(self.engine.evaluate("25%"), 0.25)
        self.assertAlmostEqual(self.engine.evaluate("100 * 50%"), 50.0)

    def test_modulo_operator(self):
        """Test modulo operator support"""
        self.assertAlmostEqual(self.engine.evaluate("10 % 3"), 1.0)
        self.assertAlmostEqual(self.engine.evaluate("10%3"), 1.0)
        self.assertAlmostEqual(self.engine.evaluate("5 % 2"), 1.0)
    
    def test_factorial(self):
        """Test factorial function"""
        self.assertAlmostEqual(self.engine.evaluate("5!"), 120.0)
        self.assertAlmostEqual(self.engine.evaluate("0!"), 1.0)
        self.assertAlmostEqual(self.engine.evaluate("1!"), 1.0)
        self.assertAlmostEqual(self.engine.evaluate("factorial(6)"), 720.0)
    
    def test_square_root(self):
        """Test square root function"""
        self.assertAlmostEqual(self.engine.evaluate("sqrt(16)"), 4.0)
        self.assertAlmostEqual(self.engine.evaluate("sqrt(25)"), 5.0)
        self.assertAlmostEqual(self.engine.evaluate("sqrt(2)"), math.sqrt(2), places=5)
    
    def test_trigonometric_degrees(self):
        """Test trigonometric functions in degrees"""
        # Sine
        self.assertAlmostEqual(self.engine.evaluate("sin(30)", angle_mode="DEG"), 0.5, places=5)
        self.assertAlmostEqual(self.engine.evaluate("sin(90)", angle_mode="DEG"), 1.0, places=5)
        
        # Cosine
        self.assertAlmostEqual(self.engine.evaluate("cos(0)", angle_mode="DEG"), 1.0, places=5)
        self.assertAlmostEqual(self.engine.evaluate("cos(60)", angle_mode="DEG"), 0.5, places=5)
        
        # Tangent
        self.assertAlmostEqual(self.engine.evaluate("tan(45)", angle_mode="DEG"), 1.0, places=5)
    
    def test_trigonometric_radians(self):
        """Test trigonometric functions in radians"""
        # Sine
        self.assertAlmostEqual(self.engine.evaluate("sin(1.5708)", angle_mode="RAD"), 1.0, places=3)
        
        # Cosine
        self.assertAlmostEqual(self.engine.evaluate("cos(0)", angle_mode="RAD"), 1.0, places=5)
        
        # Tangent
        self.assertAlmostEqual(self.engine.evaluate("tan(0.7854)", angle_mode="RAD"), 1.0, places=3)
    
    def test_inverse_trigonometric(self):
        """Test inverse trigonometric functions"""
        # Arcsine
        self.assertAlmostEqual(self.engine.evaluate("asin(0.5)", angle_mode="DEG"), 30.0, places=3)
        
        # Arccosine
        self.assertAlmostEqual(self.engine.evaluate("acos(0.5)", angle_mode="DEG"), 60.0, places=3)
        
        # Arctangent
        self.assertAlmostEqual(self.engine.evaluate("atan(1)", angle_mode="DEG"), 45.0, places=3)
    
    def test_logarithms(self):
        """Test logarithmic functions"""
        # Common logarithm
        self.assertAlmostEqual(self.engine.evaluate("log(100)"), 2.0, places=5)
        self.assertAlmostEqual(self.engine.evaluate("log(1000)"), 3.0, places=5)
        
        # Natural logarithm
        self.assertAlmostEqual(self.engine.evaluate("ln(2.7183)"), 1.0, places=3)
        self.assertAlmostEqual(self.engine.evaluate("ln(1)"), 0.0, places=5)
    
    def test_constants(self):
        """Test mathematical constants"""
        self.assertAlmostEqual(self.engine.evaluate("π"), math.pi, places=5)
        self.assertAlmostEqual(self.engine.evaluate("e"), math.e, places=5)
        self.assertAlmostEqual(self.engine.evaluate("2*π"), 2*math.pi, places=5)
    
    def test_absolute_value(self):
        """Test absolute value function"""
        self.assertAlmostEqual(self.engine.evaluate("abs(-5)"), 5.0)
        self.assertAlmostEqual(self.engine.evaluate("abs(5)"), 5.0)
        self.assertAlmostEqual(self.engine.evaluate("abs(0)"), 0.0)
    
    def test_division_by_zero_error(self):
        """Test division by zero error handling"""
        with self.assertRaises(CalculatorError):
            self.engine.evaluate("10 / 0")
        
        with self.assertRaises(CalculatorError):
            self.engine.evaluate("5 / (3 - 3)")
    
    def test_domain_errors(self):
        """Test domain error handling"""
        # Square root of negative
        with self.assertRaises(CalculatorError):
            self.engine.evaluate("sqrt(-1)")
        
        # Log of negative or zero
        with self.assertRaises(CalculatorError):
            self.engine.evaluate("log(0)")
        
        with self.assertRaises(CalculatorError):
            self.engine.evaluate("log(-5)")
        
        with self.assertRaises(CalculatorError):
            self.engine.evaluate("ln(0)")
        
        # Arcsine/arccosine domain
        with self.assertRaises(CalculatorError):
            self.engine.evaluate("asin(2)")
        
        with self.assertRaises(CalculatorError):
            self.engine.evaluate("acos(-2)")
    
    def test_factorial_errors(self):
        """Test factorial error handling"""
        # Negative factorial
        with self.assertRaises(CalculatorError):
            self.engine.evaluate("(-5)!")
        
        # Non-integer factorial
        with self.assertRaises(CalculatorError):
            self.engine.evaluate("factorial(3.5)")
    
    def test_syntax_errors(self):
        """Test syntax error handling"""
        with self.assertRaises(CalculatorError):
            self.engine.evaluate("2 +")
        
        with self.assertRaises(CalculatorError):
            self.engine.evaluate("* 3")
        
        with self.assertRaises(CalculatorError):
            self.engine.evaluate("2 3") 
    
    def test_complex_expressions(self):
        """Test complex mathematical expressions"""
        # Combination of operations
        result = self.engine.evaluate("2^3 + sqrt(16) - 3!")
        expected = 8 + 4 - 6  # 6
        self.assertAlmostEqual(result, expected)
        
        # Nested functions
        result = self.engine.evaluate("sqrt(sin(30)^2 + cos(30)^2)", angle_mode="DEG")
        self.assertAlmostEqual(result, 1.0, places=5)
        
        # Mixed operations with constants
        result = self.engine.evaluate("π * 2^2")
        expected = math.pi * 4
        self.assertAlmostEqual(result, expected, places=5)
    
    def test_empty_expression(self):
        """Test empty expression handling"""
        self.assertAlmostEqual(self.engine.evaluate(""), 0.0)
        self.assertAlmostEqual(self.engine.evaluate("   "), 0.0)
    
    def test_whitespace_handling(self):
        """Test whitespace in expressions"""
        self.assertAlmostEqual(self.engine.evaluate("  2  +  3  "), 5.0)
        self.assertAlmostEqual(self.engine.evaluate("sin( 30 )", angle_mode="DEG"), 0.5, places=5)
    
    def test_implicit_multiplication(self):
        """Test implicit multiplication"""
        self.assertAlmostEqual(self.engine.evaluate("2π"), 2*math.pi, places=5)
        self.assertAlmostEqual(self.engine.evaluate("3(2+1)"), 9.0)
        self.assertAlmostEqual(self.engine.evaluate("(2+1)(3+1)"), 12.0)

class TestCalculatorMethods(unittest.TestCase):
    """Test individual calculator methods"""
    
    def setUp(self):
        """Set up test fixtures"""
        self.engine = CalculatorEngine()
    
    def test_helper_methods(self):
        """Test helper calculation methods"""
        self.assertEqual(self.engine.add(2, 3), 5.0)
        self.assertEqual(self.engine.subtract(5, 2), 3.0)
        self.assertEqual(self.engine.multiply(4, 3), 12.0)
        self.assertEqual(self.engine.divide(10, 2), 5.0)
        self.assertEqual(self.engine.power(2, 3), 8.0)
        self.assertEqual(self.engine.percentage(50), 0.5)
    
    def test_trigonometric_methods(self):
        """Test trigonometric methods"""
        self.assertAlmostEqual(self.engine.sin_deg(30), 0.5, places=5)
        self.assertAlmostEqual(self.engine.cos_deg(60), 0.5, places=5)
        self.assertAlmostEqual(self.engine.tan_deg(45), 1.0, places=5)
    
    def test_reciprocal(self):
        """Test reciprocal function"""
        self.assertAlmostEqual(self.engine.reciprocal(2), 0.5)
        self.assertAlmostEqual(self.engine.reciprocal(0.25), 4.0)
        
        with self.assertRaises(CalculatorError):
            self.engine.reciprocal(0)

def run_tests():
    """Run all tests"""
    # Create test suite
    loader = unittest.TestLoader()
    suite = unittest.TestSuite()
    
    # Add test cases
    suite.addTests(loader.loadTestsFromTestCase(TestCalculatorEngine))
    suite.addTests(loader.loadTestsFromTestCase(TestCalculatorMethods))
    
    # Run tests
    runner = unittest.TextTestRunner(verbosity=2)
    result = runner.run(suite)
    
    # Return success status
    return result.wasSuccessful()

if __name__ == "__main__":
    success = run_tests()
    exit(0 if success else 1)