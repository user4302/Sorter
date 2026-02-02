"""
Automated tests for MediaFileOrganizer

These tests run without manual input by using temporary directories
and direct function calls.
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

# Import the classes we're testing
from sorter.core.organizer import MediaFileOrganizer
from sorter.core.models import OrganizationResult
from sorter.utils.constants import (
    SORT_ALPHABETICAL, SORT_BY_DATE, 
    VIDEO_EXTENSIONS, AUDIO_EXTENSIONS
)

class TestMediaFileOrganizer(unittest.TestCase):
    """Test the MediaFileOrganizer class with automated setup."""
    
    def setUp(self):
        """Set up test environment before each test."""
        # Create temporary directory for testing
        self.test_dir = Path(tempfile.mkdtemp())
        self.source_dir = self.test_dir / "source"
        self.source_dir.mkdir()
        
    def tearDown(self):
        """Clean up after each test."""
        # Remove temporary directory
        if self.test_dir.exists():
            shutil.rmtree(self.test_dir)
    
    def create_test_files(self, filenames, extensions=None):
        """Helper method to create test files."""
        if extensions is None:
            extensions = VIDEO_EXTENSIONS
        
        for i, filename in enumerate(filenames):
            file_path = self.source_dir / filename
            if file_path.suffix.lower() not in extensions:
                # Add valid extension if needed
                file_path = self.source_dir / f"{filename}{extensions[0]}"
            
            file_path.touch()
            
            # Set different modification times for testing date sorting
            mod_time = datetime(2024, 1, 1) + timedelta(days=i)
            mod_timestamp = mod_time.timestamp()
            os.utime(file_path, (mod_timestamp, mod_timestamp))
        
        return len(filenames)
    
    def test_organizer_initialization(self):
        """Test that organizer initializes correctly."""
        organizer = MediaFileOrganizer(self.source_dir, 10, SORT_ALPHABETICAL, '2')
        
        self.assertEqual(organizer.source_path, self.source_dir)
        self.assertEqual(organizer.files_per_folder, 10)
        self.assertEqual(organizer.sort_mode, SORT_ALPHABETICAL)
        self.assertEqual(organizer.file_type_category, '2')
        self.assertEqual(organizer.extensions, VIDEO_EXTENSIONS)
    
    def test_discover_files_empty_directory(self):
        """Test file discovery in empty directory."""
        organizer = MediaFileOrganizer(self.source_dir, 5, SORT_ALPHABETICAL, '2')
        organizer.discover_files()
        
        self.assertEqual(len(organizer.discovered_files), 0)
    
    def test_discover_files_with_videos(self):
        """Test file discovery with video files."""
        # Create test files
        self.create_test_files(['video1', 'video2', 'movie1'])
        
        organizer = MediaFileOrganizer(self.source_dir, 5, SORT_ALPHABETICAL, '2')
        organizer.discover_files()
        
        self.assertEqual(len(organizer.discovered_files), 3)
        
        # Check that all discovered files have video extensions
        for file_info in organizer.discovered_files:
            self.assertIn(file_info['ext'], VIDEO_EXTENSIONS)
    
    def test_alphabetical_sorting(self):
        """Test alphabetical sorting of files."""
        # Create files in non-alphabetical order
        self.create_test_files(['zebra', 'apple', 'banana'])
        
        organizer = MediaFileOrganizer(self.source_dir, 5, SORT_ALPHABETICAL, '2')
        sorted_files = organizer.sort_files()
        
        # Check that files are sorted alphabetically
        filenames = [f['file'] for f in sorted_files]
        self.assertTrue(filenames[0].lower().startswith('apple'))
        self.assertTrue(filenames[1].lower().startswith('banana'))
        self.assertTrue(filenames[2].lower().startswith('zebra'))
    
    def test_date_sorting(self):
        """Test date-based sorting of files."""
        # Create files with different dates
        self.create_test_files(['old', 'middle', 'new'])
        
        organizer = MediaFileOrganizer(self.source_dir, 5, SORT_BY_DATE, '2')
        sorted_files = organizer.sort_files()
        
        # Check that files are sorted by date (oldest first)
        dates = [f['mod_time'] for f in sorted_files]
        self.assertEqual(dates, sorted(dates))
    
    def test_organize_files_by_number(self):
        """Test organizing files into numbered folders."""
        # Create test files
        self.create_test_files(['video1', 'video2', 'video3', 'video4', 'video5'])
        
        organizer = MediaFileOrganizer(self.source_dir, 2, SORT_ALPHABETICAL, '2')
        result = organizer.organize_files_into_folders()
        
        # Check results
        self.assertTrue(result.success)
        self.assertEqual(result.files_moved, 5)
        self.assertEqual(result.files_failed, 0)
        self.assertEqual(result.folders_created, 3)  # 5 files / 2 per folder = 3 folders
        
        # Check that folders were created
        folder1 = self.source_dir / "1 (2 Files)"
        folder2 = self.source_dir / "2 (2 Files)"
        folder3 = self.source_dir / "3 (2 Files)"
        
        self.assertTrue(folder1.exists())
        self.assertTrue(folder2.exists())
        self.assertTrue(folder3.exists())
        
        # Check that files were moved
        self.assertEqual(len(list(folder1.glob('*'))), 2)
        self.assertEqual(len(list(folder2.glob('*'))), 2)
        self.assertEqual(len(list(folder3.glob('*'))), 1)
    
    def test_organize_files_by_date(self):
        """Test organizing files by date structure."""
        # Create files with specific dates
        base_time = datetime(2024, 1, 15, 10, 0, 0)
        test_files_with_dates = [
            ("video1.mp4", base_time),
            ("video2.mkv", base_time + timedelta(days=1)),
            ("video3.mp4", base_time),
            ("video4.mkv", base_time + timedelta(days=2)),
        ]
        
        for filename, mod_time in test_files_with_dates:
            file_path = self.source_dir / filename
            file_path.touch()
            mod_timestamp = mod_time.timestamp()
            os.utime(file_path, (mod_timestamp, mod_timestamp))
        
        organizer = MediaFileOrganizer(self.source_dir, None, SORT_BY_DATE, '2')
        result = organizer.organize_files_by_date()
        
        # Check results
        self.assertTrue(result.success)
        self.assertEqual(result.files_moved, 4)
        self.assertEqual(result.files_failed, 0)
        
        # Check date structure
        year_folder = self.source_dir / "2024"
        jan_folder = year_folder / "01-January"
        day_15_folder = jan_folder / "15"
        day_16_folder = jan_folder / "16"
        day_17_folder = jan_folder / "17"
        
        self.assertTrue(year_folder.exists())
        self.assertTrue(jan_folder.exists())
        self.assertTrue(day_15_folder.exists())
        self.assertTrue(day_16_folder.exists())
        self.assertTrue(day_17_folder.exists())
        
        # Check files are in correct day folders
        self.assertTrue((day_15_folder / "video1.mp4").exists())
        self.assertTrue((day_15_folder / "video3.mp4").exists())
        self.assertTrue((day_16_folder / "video2.mkv").exists())
        self.assertTrue((day_17_folder / "video4.mkv").exists())
    
    def test_file_type_filtering(self):
        """Test that file type filtering works correctly."""
        # Create mixed file types
        (self.source_dir / "video.mp4").touch()
        (self.source_dir / "audio.mp3").touch()
        (self.source_dir / "image.jpg").touch()
        
        # Test video-only filtering
        organizer = MediaFileOrganizer(self.source_dir, 5, SORT_ALPHABETICAL, '2')  # '2' = videos
        organizer.discover_files()
        
        self.assertEqual(len(organizer.discovered_files), 1)
        self.assertEqual(organizer.discovered_files[0]['ext'], '.mp4')
        
        # Test audio-only filtering
        organizer_audio = MediaFileOrganizer(self.source_dir, 5, SORT_ALPHABETICAL, '3')  # '3' = audio
        organizer_audio.discover_files()
        
        self.assertEqual(len(organizer_audio.discovered_files), 1)
        self.assertEqual(organizer_audio.discovered_files[0]['ext'], '.mp3')
    
    def test_nonexistent_directory(self):
        """Test handling of nonexistent source directory."""
        nonexistent_path = Path("C:\\definitely\\does\\not\\exist")
        organizer = MediaFileOrganizer(nonexistent_path, 5, SORT_ALPHABETICAL, '2')
        result = organizer.organize_files_into_folders()
        
        self.assertFalse(result.success)
        self.assertGreater(len(result.errors), 0)
        self.assertIn("does not exist", result.errors[0])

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

if __name__ == '__main__':
    # Configure logging for tests
    import logging
    logging.basicConfig(level=logging.WARNING)  # Reduce noise during tests
    
    unittest.main()
