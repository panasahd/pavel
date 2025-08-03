#!/usr/bin/env python3
"""
Data processing module with performance issues and memory leaks.
"""

import time
import random
from typing import List, Dict, Any
import gc

class DataProcessor:
    """A data processor with performance issues."""
    
    def __init__(self):
        self.data_cache = {}  # BUG 4: Memory leak - cache never cleared
        self.processed_data = []
    
    def process_large_dataset(self, data: List[int]) -> List[int]:
        """Process a large dataset with inefficient algorithm."""
        # BUG 5: Performance issue - O(n²) algorithm instead of O(n)
        result = []
        for i in range(len(data)):
            for j in range(len(data)):
                if data[i] == data[j]:
                    result.append(data[i])
        return result
    
    def find_duplicates(self, data: List[int]) -> List[int]:
        """Find duplicate values in a list."""
        # BUG 6: Performance issue - inefficient duplicate finding
        duplicates = []
        for i in range(len(data)):
            for j in range(i + 1, len(data)):
                if data[i] == data[j] and data[i] not in duplicates:
                    duplicates.append(data[i])
        return duplicates
    
    def cache_data(self, key: str, value: Any):
        """Cache data with no size limit."""
        # BUG 4 continuation: Memory leak - unlimited cache growth
        self.data_cache[key] = value
    
    def get_cached_data(self, key: str) -> Any:
        """Get cached data."""
        return self.data_cache.get(key)
    
    def process_with_delay(self, data: List[int]) -> List[int]:
        """Process data with unnecessary delays."""
        # BUG 7: Performance issue - unnecessary sleep
        result = []
        for item in data:
            time.sleep(0.1)  # Unnecessary delay
            result.append(item * 2)
        return result
    
    def memory_intensive_operation(self, size: int) -> List[int]:
        """Create a large list that's not properly managed."""
        # BUG 8: Memory issue - large objects not properly cleaned up
        large_list = []
        for i in range(size):
            large_list.append([i] * 1000)  # Create large nested lists
        return large_list
    
    def inefficient_string_concatenation(self, strings: List[str]) -> str:
        """Concatenate strings inefficiently."""
        # BUG 9: Performance issue - string concatenation in loop
        result = ""
        for s in strings:
            result += s  # Inefficient string concatenation
        return result

def main():
    """Main function to demonstrate performance issues."""
    processor = DataProcessor()
    
    # Test performance issues
    print("Testing Data Processor:")
    
    # Test inefficient duplicate finding
    test_data = [1, 2, 3, 4, 5, 1, 2, 3]
    print(f"Finding duplicates in {test_data}")
    duplicates = processor.find_duplicates(test_data)
    print(f"Duplicates: {duplicates}")
    
    # Test memory leak
    print("\nTesting memory leak:")
    for i in range(1000):
        processor.cache_data(f"key_{i}", f"value_{i}" * 100)
    
    # Test inefficient string concatenation
    strings = ["Hello", " ", "World", "!", " ", "This", " ", "is", " ", "slow"]
    result = processor.inefficient_string_concatenation(strings)
    print(f"Concatenated string: {result}")
    
    # Test large dataset processing
    large_data = list(range(100))
    print(f"\nProcessing large dataset of {len(large_data)} items...")
    processed = processor.process_large_dataset(large_data)
    print(f"Processed {len(processed)} items")

if __name__ == "__main__":
    main()