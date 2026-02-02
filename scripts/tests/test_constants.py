"""
Test constants and configuration
"""

import unittest
import sys
from pathlib import Path

# Add the parent directory to the path so we can import sorter
sys.path.insert(0, str(Path(__file__).parent.parent))

from sorter.utils.constants import (
    VIDEO_EXTENSIONS, AUDIO_EXTENSIONS, IMAGE_EXTENSIONS, 
    DOCUMENT_EXTENSIONS, ARCHIVE_EXTENSIONS, ALL_EXTENSIONS,
    FILE_TYPE_CATEGORIES, SORT_ALPHABETICAL, SORT_BY_DATE,
    FOLDER_NAME_TEMPLATE, MAX_FILES_PER_FOLDER_WARNING,
    SIZE_CATEGORIES, VIDEO_DURATION_CATEGORIES, IMAGE_RESOLUTION_CATEGORIES,
    METADATA_EXTRACTION_PRIORITY
)

class TestConstants(unittest.TestCase):
    """Test that all constants are properly defined."""
    
    def test_file_extensions(self):
        """Test that file extension constants are properly defined."""
        # Test that all extension lists contain valid extensions
        for ext in VIDEO_EXTENSIONS:
            self.assertTrue(ext.startswith('.'))
            self.assertTrue(ext.islower())
        
        for ext in AUDIO_EXTENSIONS:
            self.assertTrue(ext.startswith('.'))
            self.assertTrue(ext.islower())
            
        for ext in IMAGE_EXTENSIONS:
            self.assertTrue(ext.startswith('.'))
            self.assertTrue(ext.islower())
            
        for ext in DOCUMENT_EXTENSIONS:
            self.assertTrue(ext.startswith('.'))
            self.assertTrue(ext.islower())
            
        for ext in ARCHIVE_EXTENSIONS:
            self.assertTrue(ext.startswith('.'))
            self.assertTrue(ext.islower())
    
    def test_all_extensions(self):
        """Test that ALL_EXTENSIONS includes all other extension lists."""
        expected_all = (VIDEO_EXTENSIONS + AUDIO_EXTENSIONS + 
                       IMAGE_EXTENSIONS + DOCUMENT_EXTENSIONS + ARCHIVE_EXTENSIONS)
        
        self.assertEqual(set(ALL_EXTENSIONS), set(expected_all))
        self.assertEqual(len(ALL_EXTENSIONS), len(expected_all))
    
    def test_file_type_categories(self):
        """Test that file type categories are properly defined."""
        # Test that all expected categories exist
        expected_keys = ['1', '2', '3', '4', '5', '6']
        self.assertEqual(set(FILE_TYPE_CATEGORIES.keys()), set(expected_keys))
        
        # Test that each category has required fields
        for key, category in FILE_TYPE_CATEGORIES.items():
            self.assertIn('name', category)
            self.assertIn('extensions', category)
            self.assertIsInstance(category['extensions'], list)
            self.assertGreater(len(category['extensions']), 0)
        
        # Test specific categories
        self.assertEqual(FILE_TYPE_CATEGORIES['1']['name'], 'All Files')
        self.assertEqual(FILE_TYPE_CATEGORIES['1']['extensions'], ALL_EXTENSIONS)
        
        self.assertEqual(FILE_TYPE_CATEGORIES['2']['name'], 'Video Files Only')
        self.assertEqual(FILE_TYPE_CATEGORIES['2']['extensions'], VIDEO_EXTENSIONS)
        
        self.assertEqual(FILE_TYPE_CATEGORIES['3']['name'], 'Audio Files Only')
        self.assertEqual(FILE_TYPE_CATEGORIES['3']['extensions'], AUDIO_EXTENSIONS)
    
    def test_sorting_constants(self):
        """Test sorting mode constants."""
        self.assertEqual(SORT_ALPHABETICAL, 'alphabetical')
        self.assertEqual(SORT_BY_DATE, 'date')
    
    def test_folder_configuration(self):
        """Test folder configuration constants."""
        self.assertIsInstance(FOLDER_NAME_TEMPLATE, str)
        self.assertIn('{index}', FOLDER_NAME_TEMPLATE)
        self.assertIn('{count}', FOLDER_NAME_TEMPLATE)
        
        self.assertIsInstance(MAX_FILES_PER_FOLDER_WARNING, int)
        self.assertGreater(MAX_FILES_PER_FOLDER_WARNING, 0)
    
    def test_size_categories(self):
        """Test size-based sorting categories."""
        for key, category in SIZE_CATEGORIES.items():
            self.assertIn('max_size', category)
            self.assertIn('name', category)
            self.assertIsInstance(category['max_size'], (int, float))
            self.assertIsInstance(category['name'], str)
            self.assertGreater(category['max_size'], 0)
        
        # Test that sizes are in ascending order
        sizes = [cat['max_size'] for cat in SIZE_CATEGORIES.values()]
        self.assertEqual(sizes, sorted(sizes))
    
    def test_video_duration_categories(self):
        """Test video duration categories."""
        for key, category in VIDEO_DURATION_CATEGORIES.items():
            self.assertIn('max_duration', category)
            self.assertIn('name', category)
            self.assertIsInstance(category['max_duration'], (int, float))
            self.assertIsInstance(category['name'], str)
            self.assertGreater(category['max_duration'], 0)
    
    def test_image_resolution_categories(self):
        """Test image resolution categories."""
        for key, category in IMAGE_RESOLUTION_CATEGORIES.items():
            self.assertIn('max_resolution', category)
            self.assertIn('name', category)
            self.assertIsInstance(category['max_resolution'], (int, float))
            self.assertIsInstance(category['name'], str)
            self.assertGreater(category['max_resolution'], 0)
    
    def test_metadata_extraction_priority(self):
        """Test metadata extraction priority configuration."""
        for media_type, priorities in METADATA_EXTRACTION_PRIORITY.items():
            self.assertIsInstance(priorities, list)
            self.assertGreater(len(priorities), 0)
            for priority in priorities:
                self.assertIsInstance(priority, str)

if __name__ == '__main__':
    unittest.main()
