import math
import re
import ast
import operator
from typing import Literal, Union, Dict, Callable
from functools import reduce

class CalculatorError(Exception):
    """Custom exception for calculator errors"""
    pass

class CalculatorEngine:
    """
    Safe calculator engine that evaluates mathematical expressions
    without using eval() directly
    """
    
    def __init__(self):
        # Safe mathematical operators
        self.operators = {
            ast.Add: operator.add,
            ast.Sub: operator.sub,
            ast.Mult: operator.mul,
            ast.Div: operator.truediv,
            ast.Mod: operator.mod,
            ast.Pow: operator.pow,
            ast.USub: operator.neg,
            ast.UAdd: operator.pos,
        }
        
        # Safe mathematical functions
        self.functions = {
            'sin': lambda x, mode: math.sin(math.radians(x) if mode == "DEG" else x),
            'cos': lambda x, mode: math.cos(math.radians(x) if mode == "DEG" else x),
            'tan': lambda x, mode: math.tan(math.radians(x) if mode == "DEG" else x),
            'asin': lambda x, mode: math.degrees(math.asin(x)) if mode == "DEG" else math.asin(x),
            'acos': lambda x, mode: math.degrees(math.acos(x)) if mode == "DEG" else math.acos(x),
            'atan': lambda x, mode: math.degrees(math.atan(x)) if mode == "DEG" else math.atan(x),
            'ln': lambda x, mode: math.log(x),
            'log': lambda x, mode: math.log10(x),
            'sqrt': lambda x, mode: math.sqrt(x),
            'abs': lambda x, mode: abs(x),
            'factorial': lambda x, mode: math.factorial(int(x)),
            'root': lambda x, n, mode: x ** (1/n),
        }
        
        # Constants
        self.constants = {
            'π': math.pi,
            'pi': math.pi,
            'e': math.e,
        }
    
    def evaluate(self, expression: str, *, angle_mode: Literal["DEG", "RAD"] = "DEG") -> float:
        """
        Safely evaluate a mathematical expression
        
        Args:
            expression: Mathematical expression string
            angle_mode: Angle mode for trigonometric functions
            
        Returns:
            Numerical result
            
        Raises:
            CalculatorError: For any calculation errors
        """
        try:
            # Preprocess expression
            processed = self._preprocess_expression(expression)
            
            # Parse and evaluate
            result = self._safe_eval(processed, angle_mode)
            
            # Check for invalid results
            if math.isnan(result) or math.isinf(result):
                raise CalculatorError("Result is undefined")
                
            return result
            
        except ZeroDivisionError:
            raise CalculatorError("Division by zero")
        except ValueError as e:
            raise CalculatorError(f"Math error: {str(e)}")
        except OverflowError:
            raise CalculatorError("Number too large")
        except Exception as e:
            raise CalculatorError(f"Invalid expression: {str(e)}")
    
    def _preprocess_expression(self, expr: str) -> str:
        """
        Preprocess expression to handle special cases
        """
        if expr is None:
            return '0'

        expr = expr.strip()

        # Handle empty expression
        if not expr:
            return '0'

        # Remove whitespace only around operators and parentheses so that
        # malformed input like '2 3' remains invalid syntax.
        expr = re.sub(r'\s*([+\-*/%^(),])\s*', r'\1', expr)

        # Replace the Unicode pi symbol with the supported identifier and
        # leave constants as names so implicit multiplication can be parsed
        # correctly before evaluation.
        expr = expr.replace('π', 'pi')

        # Handle percentage only when it is a suffix, not a modulo operator.
        expr = re.sub(r'(\d+(?:\.\d+)?)%(?![0-9A-Za-z(])', r'(\1/100)', expr)

        # Handle factorial (convert x! to factorial(x))
        expr = re.sub(r'(\d+(?:\.\d+)?)!', r'factorial(\1)', expr)

        # Handle implicit multiplication (e.g., 2pi -> 2*pi)
        expr = re.sub(r'(\d)([a-zA-Z(])', r'\1*\2', expr)
        expr = re.sub(r'(\))(\d)', r'\1*\2', expr)
        expr = re.sub(r'(\))([a-zA-Z(])', r'\1*\2', expr)

        # Handle powers (convert ^ to **)
        expr = expr.replace('^', '**')

        return expr
    
    def _safe_eval(self, expr: str, angle_mode: str) -> float:
        """
        Safely evaluate expression using AST
        """
        try:
            # Parse expression into AST
            node = ast.parse(expr, mode='eval')
            return self._eval_node(node.body, angle_mode)
        except SyntaxError:
            raise CalculatorError("Invalid syntax")
    
    def _eval_node(self, node, angle_mode: str) -> float:
        """
        Recursively evaluate AST nodes
        """
        if isinstance(node, ast.Constant):  # Python 3.8+
            return float(node.value)
        elif isinstance(node, ast.Num):  # Python < 3.8
            return float(node.n)
        elif isinstance(node, ast.Name):
            # Handle constants
            if node.id in self.constants:
                return self.constants[node.id]
            else:
                raise CalculatorError(f"Unknown identifier: {node.id}")
        elif isinstance(node, ast.BinOp):
            left = self._eval_node(node.left, angle_mode)
            right = self._eval_node(node.right, angle_mode)
            op_func = self.operators.get(type(node.op))
            if op_func:
                return float(op_func(left, right))
            else:
                raise CalculatorError(f"Unsupported operation: {type(node.op)}")
        elif isinstance(node, ast.UnaryOp):
            operand = self._eval_node(node.operand, angle_mode)
            op_func = self.operators.get(type(node.op))
            if op_func:
                return float(op_func(operand))
            else:
                raise CalculatorError(f"Unsupported unary operation: {type(node.op)}")
        elif isinstance(node, ast.Call):
            # Handle function calls
            func_name = node.func.id
            if func_name in self.functions:
                args = [self._eval_node(arg, angle_mode) for arg in node.args]
                func = self.functions[func_name]
                
                # Special handling for functions that need angle mode
                if func_name in ['sin', 'cos', 'tan', 'asin', 'acos', 'atan']:
                    if len(args) != 1:
                        raise CalculatorError(f"{func_name} requires exactly 1 argument")
                    return float(func(args[0], angle_mode))
                elif func_name in ['ln', 'log', 'sqrt', 'abs']:
                    if len(args) != 1:
                        raise CalculatorError(f"{func_name} requires exactly 1 argument")
                    return float(func(args[0], angle_mode))
                elif func_name == 'factorial':
                    if len(args) != 1:
                        raise CalculatorError("factorial requires exactly 1 argument")
                    if args[0] < 0 or args[0] != int(args[0]):
                        raise CalculatorError("factorial requires non-negative integer")
                    return float(func(args[0], angle_mode))
                elif func_name == 'root':
                    if len(args) != 2:
                        raise CalculatorError("root requires exactly 2 arguments (number, root)")
                    if args[1] == 0:
                        raise CalculatorError("Root degree cannot be zero")
                    return float(func(args[0], args[1], angle_mode))
                else:
                    return float(func(*args, angle_mode))
            else:
                raise CalculatorError(f"Unknown function: {func_name}")
        else:
            raise CalculatorError(f"Unsupported node type: {type(node)}")
    
    # Helper methods for specific calculations
    def add(self, a: float, b: float) -> float:
        """Addition"""
        return a + b
    
    def subtract(self, a: float, b: float) -> float:
        """Subtraction"""
        return a - b
    
    def multiply(self, a: float, b: float) -> float:
        """Multiplication"""
        return a * b
    
    def divide(self, a: float, b: float) -> float:
        """Division with zero check"""
        if b == 0:
            raise CalculatorError("Division by zero")
        return a / b
    
    def power(self, base: float, exponent: float) -> float:
        """Power operation"""
        try:
            result = base ** exponent
            if math.isnan(result) or math.isinf(result):
                raise CalculatorError("Result is undefined")
            return result
        except (ValueError, OverflowError) as e:
            raise CalculatorError(f"Power calculation error: {str(e)}")
    
    def percentage(self, value: float) -> float:
        """Convert percentage to decimal"""
        return value / 100
    
    def square_root(self, value: float) -> float:
        """Square root with negative check"""
        if value < 0:
            raise CalculatorError("Square root of negative number")
        return math.sqrt(value)
    
    def nth_root(self, value: float, n: float) -> float:
        """Nth root calculation"""
        if n == 0:
            raise CalculatorError("Root degree cannot be zero")
        if value < 0 and n % 2 == 0:
            raise CalculatorError("Even root of negative number")
        return value ** (1/n)
    
    def factorial(self, n: float) -> float:
        """Factorial with validation"""
        if n < 0 or n != int(n):
            raise CalculatorError("Factorial requires non-negative integer")
        if n > 170: 
            raise CalculatorError("Number too large for factorial")
        return math.factorial(int(n))
    
    def sin_deg(self, degrees: float) -> float:
        """Sine in degrees"""
        return math.sin(math.radians(degrees))
    
    def cos_deg(self, degrees: float) -> float:
        """Cosine in degrees"""
        return math.cos(math.radians(degrees))
    
    def tan_deg(self, degrees: float) -> float:
        """Tangent in degrees"""
        radians = math.radians(degrees)
        # Check for undefined values (90, 270, etc.)
        if abs(math.cos(radians)) < 1e-10:
            raise CalculatorError("Tangent is undefined")
        return math.tan(radians)
    
    def asin_deg(self, value: float) -> float:
        """Arcsine returning degrees"""
        if abs(value) > 1:
            raise CalculatorError("Arcsine domain error: value must be between -1 and 1")
        return math.degrees(math.asin(value))
    
    def acos_deg(self, value: float) -> float:
        """Arccosine returning degrees"""
        if abs(value) > 1:
            raise CalculatorError("Arccosine domain error: value must be between -1 and 1")
        return math.degrees(math.acos(value))
    
    def atan_deg(self, value: float) -> float:
        """Arctangent returning degrees"""
        return math.degrees(math.atan(value))
    
    def logarithm(self, value: float, base: float = 10) -> float:
        """Logarithm with base (default 10)"""
        if value <= 0:
            raise CalculatorError("Logarithm domain error: value must be positive")
        if base <= 0 or base == 1:
            raise CalculatorError("Logarithm base error: base must be positive and not 1")
        return math.log(value, base)
    
    def natural_log(self, value: float) -> float:
        """Natural logarithm"""
        if value <= 0:
            raise CalculatorError("Natural log domain error: value must be positive")
        return math.log(value)
    
    def reciprocal(self, value: float) -> float:
        """Reciprocal (1/x)"""
        if value == 0:
            raise CalculatorError("Division by zero")
        return 1 / value
    
    def absolute_value(self, value: float) -> float:
        """Absolute value"""
        return abs(value)