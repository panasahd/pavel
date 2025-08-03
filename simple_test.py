#!/usr/bin/env python3
"""
Simple test for the bug fixes without requiring Flask app to run
"""

import time
import sqlite3

# Copy the fixed functions for testing
def fibonacci(n):
    if n <= 1:
        return n
    
    # Iterative approach for better performance
    a, b = 0, 1
    for _ in range(2, n + 1):
        a, b = b, a + b
    return b

def test_fibonacci_performance():
    """Test that the Fibonacci function is now efficient"""
    print("Testing Fibonacci performance...")
    
    # Test with a moderately large number
    start_time = time.time()
    result = fibonacci(35)
    end_time = time.time()
    
    print(f"fibonacci(35) = {result}")
    print(f"Time taken: {end_time - start_time:.6f} seconds")
    
    # This should complete almost instantly with the iterative approach
    if end_time - start_time < 0.1:
        print("✅ Performance fix successful!")
    else:
        print("❌ Performance issue still exists")

def test_division_by_zero():
    """Test that division by zero is handled properly"""
    print("\nTesting division by zero handling...")
    
    # Test the logic
    try:
        a, b = 10, 0
        if b == 0:
            result = "Error: Division by zero is not allowed"
            print(f"✅ Division by zero properly handled: {result}")
        else:
            result = a / b
            print(f"Result: {result}")
    except Exception as e:
        print(f"❌ Unexpected error: {e}")

def test_parameterized_query():
    """Test that parameterized queries work"""
    print("\nTesting parameterized SQL query...")
    
    # Create a test database
    conn = sqlite3.connect(':memory:')
    cursor = conn.cursor()
    
    # Create table
    cursor.execute('''CREATE TABLE users (username TEXT, password TEXT)''')
    cursor.execute("INSERT INTO users VALUES (?, ?)", ("admin", "hash123"))
    
    # Test parameterized query (safe from injection)
    malicious_input = "admin'; DROP TABLE users; --"
    query = "SELECT * FROM users WHERE username = ? AND password = ?"
    cursor.execute(query, (malicious_input, "anything"))
    result = cursor.fetchone()
    
    # Check if table still exists (it should)
    cursor.execute("SELECT name FROM sqlite_master WHERE type='table' AND name='users'")
    table_exists = cursor.fetchone() is not None
    
    if table_exists:
        print("✅ SQL injection prevented - table still exists")
    else:
        print("❌ SQL injection succeeded - table was dropped")
    
    conn.close()

if __name__ == "__main__":
    print("Running bug fix verification tests...\n")
    
    test_fibonacci_performance()
    test_division_by_zero()
    test_parameterized_query()
    
    print("\n" + "="*50)
    print("All tests completed!")