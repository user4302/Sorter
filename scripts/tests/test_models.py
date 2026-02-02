"""
Test data models
"""

import unittest
import sys
from pathlib import Path

# Add the parent directory to the path so we can import sorter
sys.path.insert(0, str(Path(__file__).parent.parent))

from sorter.core.models import OrganizationResult

class TestOrganizationResult(unittest.TestCase):
    """Test the OrganizationResult data class."""
    
    def test_result_initialization(self):
        """Test that result initializes with default values."""
        result = OrganizationResult()
        
        self.assertFalse(result.success)
        self.assertEqual(result.files_moved, 0)
        self.assertEqual(result.files_failed, 0)
        self.assertEqual(result.folders_created, 0)
        self.assertEqual(result.errors, [])
    
    def test_result_properties(self):
        """Test result helper properties."""
        result = OrganizationResult()
        result.files_moved = 8
        result.files_failed = 2
        
        self.assertEqual(result.total_files, 10)
        self.assertEqual(result.success_rate, 80.0)
    
    def test_result_properties_zero_files(self):
        """Test result properties when no files processed."""
        result = OrganizationResult()
        
        self.assertEqual(result.total_files, 0)
        self.assertEqual(result.success_rate, 100.0)  # Should be 100% when no files
    
    def test_result_string_representation(self):
        """Test result string representation."""
        result = OrganizationResult()
        result.success = True
        result.files_moved = 5
        result.files_failed = 1
        result.folders_created = 2
        
        str_result = str(result)
        self.assertIn("SUCCESS", str_result)
        self.assertIn("5 files moved", str_result)
        self.assertIn("1 failed", str_result)
        self.assertIn("2 folders created", str_result)
    
    def test_result_string_representation_failure(self):
        """Test result string representation for failure."""
        result = OrganizationResult()
        result.success = False
        result.files_moved = 3
        result.files_failed = 2
        result.folders_created = 1
        
        str_result = str(result)
        self.assertIn("FAILED", str_result)
        self.assertIn("3 files moved", str_result)
        self.assertIn("2 failed", str_result)
        self.assertIn("1 folders created", str_result)
    
    def test_result_error_handling(self):
        """Test error handling in result."""
        result = OrganizationResult()
        result.errors.append("Test error 1")
        result.errors.append("Test error 2")
        
        self.assertEqual(len(result.errors), 2)
        self.assertIn("Test error 1", result.errors)
        self.assertIn("Test error 2", result.errors)

if __name__ == '__main__':
    unittest.main()
