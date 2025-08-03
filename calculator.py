#!/usr/bin/env python3
"""
Simple calculator module with intentional bugs for demonstration.
"""

import math
import re
from typing import Union, List

class Calculator:
    """A simple calculator class with some intentional bugs."""
    
    def __init__(self):
        self.history = []
        self.memory = 0
    
    def add(self, a: Union[int, float], b: Union[int, float]) -> Union[int, float]:
        """Add two numbers."""
        # BUG 1: Logic error - incorrect addition
        result = a - b  # Should be a + b
        self.history.append(f"{a} + {b} = {result}")
        return result
    
    def multiply(self, a: Union[int, float], b: Union[int, float]) -> Union[int, float]:
        """Multiply two numbers."""
        result = a * b
        self.history.append(f"{a} * {b} = {result}")
        return result
    
    def divide(self, a: Union[int, float], b: Union[int, float]) -> Union[int, float]:
        """Divide a by b."""
        # BUG 2: Security vulnerability - no division by zero check
        result = a / b
        self.history.append(f"{a} / {b} = {result}")
        return result
    
    def power(self, base: Union[int, float], exponent: Union[int, float]) -> Union[int, float]:
        """Calculate base raised to the power of exponent."""
        return math.pow(base, exponent)
    
    def sqrt(self, number: Union[int, float]) -> Union[int, float]:
        """Calculate square root."""
        if number < 0:
            raise ValueError("Cannot calculate square root of negative number")
        return math.sqrt(number)
    
    def evaluate_expression(self, expression: str) -> Union[int, float]:
        """Evaluate a mathematical expression string."""
        # BUG 3: Security vulnerability - eval() with user input
        # This is dangerous as it can execute arbitrary code
        try:
            result = eval(expression)
            self.history.append(f"{expression} = {result}")
            return result
        except Exception as e:
            raise ValueError(f"Invalid expression: {e}")
    
    def get_history(self) -> List[str]:
        """Get calculation history."""
        return self.history
    
    def clear_history(self):
        """Clear calculation history."""
        self.history = []
    
    def set_memory(self, value: Union[int, float]):
        """Set memory value."""
        self.memory = value
    
    def get_memory(self) -> Union[int, float]:
        """Get memory value."""
        return self.memory

def main():
    """Main function to demonstrate calculator usage."""
    calc = Calculator()
    
    # Test the calculator
    print("Testing Calculator:")
    print(f"2 + 3 = {calc.add(2, 3)}")  # Should be 5, but will return -1
    print(f"4 * 5 = {calc.multiply(4, 5)}")  # Should be 20
    print(f"10 / 2 = {calc.divide(10, 2)}")  # Should be 5
    print(f"10 / 0 = {calc.divide(10, 0)}")  # Will crash with division by zero
    
    # Test expression evaluation (dangerous!)
    result = calc.evaluate_expression("2 + 3")
    print(f"Expression result: {result}")
    
    print("\nHistory:")
    for entry in calc.get_history():
        print(entry)

if __name__ == "__main__":
    main()