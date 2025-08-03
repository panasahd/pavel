#!/usr/bin/env python3
"""
Fixed data processing module with performance optimizations and memory leak fixes.
"""

import time
import random
from typing import List, Dict, Any
import gc
from collections import defaultdict

class DataProcessor:
    """A fixed data processor with performance optimizations."""
    
    def __init__(self, max_cache_size: int = 1000):
        self.data_cache = {}
        self.max_cache_size = max_cache_size
        self.processed_data = []
    
    def process_large_dataset(self, data: List[int]) -> List[int]:
        """Process a large dataset with optimized algorithm."""
        # FIXED: O(n) algorithm instead of O(n²)
        result = []
        seen = set()
        for item in data:
            if item not in seen:
                result.append(item)
                seen.add(item)
        return result
    
    def find_duplicates(self, data: List[int]) -> List[int]:
        """Find duplicate values in a list efficiently."""
        # FIXED: O(n) algorithm using hash set
        seen = set()
        duplicates = set()
        for item in data:
            if item in seen:
                duplicates.add(item)
            else:
                seen.add(item)
        return list(duplicates)
    
    def cache_data(self, key: str, value: Any):
        """Cache data with size limit to prevent memory leaks."""
        # FIXED: Implemented cache size limit
        if len(self.data_cache) >= self.max_cache_size:
            # Remove oldest entry (simple LRU-like behavior)
            oldest_key = next(iter(self.data_cache))
            del self.data_cache[oldest_key]
        self.data_cache[key] = value
    
    def get_cached_data(self, key: str) -> Any:
        """Get cached data."""
        return self.data_cache.get(key)
    
    def clear_cache(self):
        """Clear the cache to free memory."""
        self.data_cache.clear()
        gc.collect()  # Force garbage collection
    
    def process_with_delay(self, data: List[int]) -> List[int]:
        """Process data without unnecessary delays."""
        # FIXED: Removed unnecessary sleep
        result = []
        for item in data:
            # Removed time.sleep(0.1) - unnecessary delay
            result.append(item * 2)
        return result
    
    def memory_intensive_operation(self, size: int) -> List[int]:
        """Create a large list with proper memory management."""
        # FIXED: Proper memory management
        large_list = []
        try:
            for i in range(size):
                large_list.append(i)  # Simplified to avoid memory issues
            return large_list
        finally:
            # Ensure cleanup happens even if exception occurs
            if len(large_list) > 10000:  # If list gets too large
                large_list.clear()
                gc.collect()
    
    def inefficient_string_concatenation(self, strings: List[str]) -> str:
        """Concatenate strings efficiently."""
        # FIXED: Use join() for efficient string concatenation
        return ''.join(strings)
    
    def process_batch(self, data: List[int], batch_size: int = 1000) -> List[int]:
        """Process data in batches to manage memory usage."""
        # FIXED: Batch processing to prevent memory issues
        result = []
        for i in range(0, len(data), batch_size):
            batch = data[i:i + batch_size]
            processed_batch = [x * 2 for x in batch]
            result.extend(processed_batch)
            
            # Force garbage collection after each batch
            if i % (batch_size * 10) == 0:
                gc.collect()
        
        return result

def main():
    """Main function to demonstrate fixed performance."""
    processor = DataProcessor(max_cache_size=100)  # Limited cache size
    
    # Test performance optimizations
    print("Testing Fixed Data Processor:")
    
    # Test efficient duplicate finding
    test_data = [1, 2, 3, 4, 5, 1, 2, 3]
    print(f"Finding duplicates in {test_data}")
    duplicates = processor.find_duplicates(test_data)
    print(f"Duplicates: {duplicates}")
    
    # Test memory leak prevention
    print("\nTesting memory leak prevention:")
    for i in range(200):  # More than max_cache_size
        processor.cache_data(f"key_{i}", f"value_{i}" * 100)
    print(f"Cache size: {len(processor.data_cache)}")  # Should be <= 100
    
    # Test efficient string concatenation
    strings = ["Hello", " ", "World", "!", " ", "This", " ", "is", " ", "fast"]
    result = processor.inefficient_string_concatenation(strings)
    print(f"Concatenated string: {result}")
    
    # Test large dataset processing
    large_data = list(range(1000))
    print(f"\nProcessing large dataset of {len(large_data)} items...")
    processed = processor.process_large_dataset(large_data)
    print(f"Processed {len(processed)} unique items")
    
    # Test batch processing
    print(f"\nBatch processing {len(large_data)} items...")
    batch_processed = processor.process_batch(large_data)
    print(f"Batch processed {len(batch_processed)} items")
    
    # Clear cache to free memory
    processor.clear_cache()
    print("Cache cleared")

if __name__ == "__main__":
    main()