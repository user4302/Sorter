#!/usr/bin/env python3
"""
Test runner for Sorter

Runs all test suites and provides a summary of results.
"""

import unittest
import sys
import os
from pathlib import Path

# Add the current directory to the path so we can import sorter
sys.path.insert(0, str(Path(__file__).parent))

def discover_and_run_tests():
    """Discover and run all test files in the tests directory."""
    # Discover all test files
    test_dir = Path(__file__).parent / "tests"
    loader = unittest.TestLoader()
    
    # Discover tests
    suite = loader.discover(str(test_dir), pattern='test_*.py')
    
    # Run tests
    runner = unittest.TextTestRunner(verbosity=2)
    result = runner.run(suite)
    
    # Print summary
    print("\n" + "="*70)
    print("TEST SUMMARY")
    print("="*70)
    print(f"Tests run: {result.testsRun}")
    print(f"Failures: {len(result.failures)}")
    print(f"Errors: {len(result.errors)}")
    print(f"Skipped: {len(result.skipped) if hasattr(result, 'skipped') else 0}")
    
    if result.wasSuccessful():
        print("✅ ALL TESTS PASSED!")
        return 0
    else:
        print("❌ SOME TESTS FAILED!")
        return 1

def run_specific_test(test_name):
    """Run a specific test module."""
    try:
        suite = unittest.TestLoader().loadTestsFromName(f"tests.{test_name}")
        runner = unittest.TextTestRunner(verbosity=2)
        result = runner.run(suite)
        return 0 if result.wasSuccessful() else 1
    except Exception as e:
        print(f"Error running test {test_name}: {e}")
        return 1

if __name__ == '__main__':
    # Configure logging to reduce noise during tests
    import logging
    logging.basicConfig(level=logging.WARNING)
    
    if len(sys.argv) > 1:
        # Run specific test
        test_name = sys.argv[1]
        print(f"Running specific test: {test_name}")
        exit_code = run_specific_test(test_name)
    else:
        # Run all tests
        print("Running all tests...")
        exit_code = discover_and_run_tests()
    
    sys.exit(exit_code)
