"""
Tests for sorting strategies
"""

import unittest
import tempfile
import shutil
import os
import sys
from pathlib import Path
from datetime import datetime, timedelta

# Add the parent directory to the path so we can import sorter
sys.path.insert(0, str(Path(__file__).parent.parent))

from sorter.strategies.factory import StrategyFactory
from sorter.strategies.base import SortingStrategy
from sorter.strategies.alphabetical import AlphabeticalStrategy
from sorter.strategies.date_based import DateBasedStrategy
from sorter.strategies.size_based import SizeBasedStrategy
from sorter.strategies.file_type import FileTypeStrategy


class TestStrategyFactory(unittest.TestCase):
    """Test the strategy factory."""
    
    def test_create_alphabetical_strategy(self):
        """Test creating alphabetical strategy."""
        strategy = StrategyFactory.create_strategy('alphabetical', {'files_per_folder': 5})
        self.assertIsInstance(strategy, AlphabeticalStrategy)
        self.assertEqual(strategy.files_per_folder, 5)
    
    def test_create_date_based_strategy(self):
        """Test creating date-based strategy."""
        strategy = StrategyFactory.create_strategy('date')
        self.assertIsInstance(strategy, DateBasedStrategy)
    
    def test_create_size_based_strategy(self):
        """Test creating size-based strategy."""
        strategy = StrategyFactory.create_strategy('size')
        self.assertIsInstance(strategy, SizeBasedStrategy)
    
    def test_create_file_type_strategy(self):
        """Test creating file type strategy."""
        strategy = StrategyFactory.create_strategy('file_type')
        self.assertIsInstance(strategy, FileTypeStrategy)
    
    def test_invalid_strategy_name(self):
        """Test that invalid strategy name raises error."""
        with self.assertRaises(ValueError):
            StrategyFactory.create_strategy('invalid_strategy')
    
    def test_invalid_alphabetical_config(self):
        """Test that invalid alphabetical config raises error."""
        with self.assertRaises(ValueError):
            StrategyFactory.create_strategy('alphabetical', {'files_per_folder': -1})
    
    def test_get_available_strategies(self):
        """Test getting available strategies."""
        strategies = StrategyFactory.get_available_strategies()
        self.assertIn('alphabetical', strategies)
        self.assertIn('date', strategies)
        self.assertIn('size', strategies)
        self.assertIn('file_type', strategies)
        
        # Check that each strategy has required info
        for strategy_name, info in strategies.items():
            self.assertIn('name', info)
            self.assertIn('description', info)
            self.assertIn('required_config', info)
            self.assertIn('optional_config', info)


class TestAlphabeticalStrategy(unittest.TestCase):
    """Test the alphabetical sorting strategy."""
    
    def setUp(self):
        """Set up test data."""
        self.strategy = AlphabeticalStrategy({'files_per_folder': 2})
        self.test_files = [
            {'file': 'zebra.mp4', 'size': 1000, 'mod_time': datetime.now(), 'ext': '.mp4', 'path': Path('/test')},
            {'file': 'apple.mp4', 'size': 2000, 'mod_time': datetime.now(), 'ext': '.mp4', 'path': Path('/test')},
            {'file': 'banana.mp4', 'size': 1500, 'mod_time': datetime.now(), 'ext': '.mp4', 'path': Path('/test')},
        ]
    
    def test_sort_files(self):
        """Test alphabetical sorting."""
        sorted_files = self.strategy.sort_files(self.test_files)
        filenames = [f['file'] for f in sorted_files]
        self.assertEqual(filenames, ['apple.mp4', 'banana.mp4', 'zebra.mp4'])
    
    def test_group_files(self):
        """Test file grouping."""
        sorted_files = self.strategy.sort_files(self.test_files)
        groups = self.strategy.group_files(sorted_files)
        
        self.assertEqual(len(groups), 2)  # 3 files with 2 per folder = 2 groups
        self.assertEqual(len(groups[0]), 2)  # First group has 2 files
        self.assertEqual(len(groups[1]), 1)  # Second group has 1 file
    
    def test_get_folder_name(self):
        """Test folder name generation."""
        folder_name = self.strategy.get_folder_name(self.test_files[:2], 1)
        self.assertEqual(folder_name, "1 (2 Files)")
    
    def test_strategy_properties(self):
        """Test strategy properties."""
        self.assertEqual(self.strategy.name, "Alphabetical")
        self.assertIn("alphabetically", self.strategy.description)
        self.assertTrue(self.strategy.validate_config())
        self.assertEqual(self.strategy.get_required_config_keys(), ['files_per_folder'])


class TestDateBasedStrategy(unittest.TestCase):
    """Test the date-based sorting strategy."""
    
    def setUp(self):
        """Set up test data."""
        self.strategy = DateBasedStrategy()
        base_time = datetime(2024, 1, 15, 10, 0, 0)
        self.test_files = [
            {'file': 'video3.mp4', 'size': 1000, 'mod_time': base_time + timedelta(days=2), 'ext': '.mp4', 'path': Path('/test')},
            {'file': 'video1.mp4', 'size': 2000, 'mod_time': base_time, 'ext': '.mp4', 'path': Path('/test')},
            {'file': 'video2.mp4', 'size': 1500, 'mod_time': base_time + timedelta(days=1), 'ext': '.mp4', 'path': Path('/test')},
        ]
    
    def test_sort_files(self):
        """Test date-based sorting."""
        sorted_files = self.strategy.sort_files(self.test_files)
        dates = [f['mod_time'] for f in sorted_files]
        self.assertEqual(dates, sorted(dates))
    
    def test_group_files(self):
        """Test file grouping by date."""
        sorted_files = self.strategy.sort_files(self.test_files)
        groups = self.strategy.group_files(sorted_files)
        
        self.assertEqual(len(groups), 3)  # 3 different dates = 3 groups
        self.assertEqual(len(groups[0]), 1)  # Each group has 1 file
        self.assertEqual(len(groups[1]), 1)
        self.assertEqual(len(groups[2]), 1)
    
    def test_get_folder_name(self):
        """Test folder name generation."""
        folder_name = self.strategy.get_folder_name([self.test_files[1]], 1)
        self.assertIn("2024", folder_name)
        self.assertIn("01-January", folder_name)
        self.assertIn("15", folder_name)
    
    def test_strategy_properties(self):
        """Test strategy properties."""
        self.assertEqual(self.strategy.name, "Date-Based")
        self.assertIn("date", self.strategy.description)
        self.assertTrue(self.strategy.validate_config())
        self.assertEqual(self.strategy.get_required_config_keys(), [])


class TestSizeBasedStrategy(unittest.TestCase):
    """Test the size-based sorting strategy."""
    
    def setUp(self):
        """Set up test data."""
        self.strategy = SizeBasedStrategy()
        self.test_files = [
            {'file': 'large.mp4', 'size': 5000000, 'mod_time': datetime.now(), 'ext': '.mp4', 'path': Path('/test')},
            {'file': 'small.mp4', 'size': 500000, 'mod_time': datetime.now(), 'ext': '.mp4', 'path': Path('/test')},
            {'file': 'medium.mp4', 'size': 2000000, 'mod_time': datetime.now(), 'ext': '.mp4', 'path': Path('/test')},
        ]
    
    def test_sort_files(self):
        """Test size-based sorting."""
        sorted_files = self.strategy.sort_files(self.test_files)
        sizes = [f['size'] for f in sorted_files]
        self.assertEqual(sizes, sorted(sizes))
    
    def test_group_files(self):
        """Test file grouping by size."""
        sorted_files = self.strategy.sort_files(self.test_files)
        groups = self.strategy.group_files(sorted_files)
        
        # Should group by size categories
        self.assertGreater(len(groups), 0)
        
        # Check that files are grouped by size
        for group in groups:
            if group:
                # All files in group should be in same size range
                first_file_size = group[0]['size']
                folder_name = self.strategy.get_folder_name(group, 1)
                self.assertIn(folder_name, ["Small Files (<10MB)", "Medium Files (10-100MB)", "Large Files (100MB-1GB)", "Huge Files (>1GB)"])
    
    def test_strategy_properties(self):
        """Test strategy properties."""
        self.assertEqual(self.strategy.name, "Size-Based")
        self.assertIn("size", self.strategy.description)
        self.assertTrue(self.strategy.validate_config())
        self.assertEqual(self.strategy.get_required_config_keys(), [])


class TestFileTypeStrategy(unittest.TestCase):
    """Test the file type sorting strategy."""
    
    def setUp(self):
        """Set up test data."""
        self.strategy = FileTypeStrategy()
        self.test_files = [
            {'file': 'video.mp4', 'size': 1000, 'mod_time': datetime.now(), 'ext': '.mp4', 'path': Path('/test')},
            {'file': 'audio.mp3', 'size': 2000, 'mod_time': datetime.now(), 'ext': '.mp3', 'path': Path('/test')},
            {'file': 'image.jpg', 'size': 1500, 'mod_time': datetime.now(), 'ext': '.jpg', 'path': Path('/test')},
        ]
    
    def test_sort_files(self):
        """Test file type sorting."""
        sorted_files = self.strategy.sort_files(self.test_files)
        extensions = [f['ext'] for f in sorted_files]
        self.assertEqual(extensions, sorted(extensions))
    
    def test_group_files(self):
        """Test file grouping by type."""
        sorted_files = self.strategy.sort_files(self.test_files)
        groups = self.strategy.group_files(sorted_files)
        
        # Should group by file type categories
        self.assertGreater(len(groups), 0)
        
        # Check that files are grouped by type
        for group in groups:
            if group:
                # All files in group should be same type category
                folder_name = self.strategy.get_folder_name(group, 1)
                self.assertIn(folder_name, ["Video Files Only", "Audio Files Only", "Image Files Only", 
                                          "Document Files Only", "Archive Files Only", "All Files"])
    
    def test_strategy_properties(self):
        """Test strategy properties."""
        self.assertEqual(self.strategy.name, "File Type")
        self.assertIn("type", self.strategy.description)
        self.assertTrue(self.strategy.validate_config())
        self.assertEqual(self.strategy.get_required_config_keys(), [])


if __name__ == '__main__':
    unittest.main()
