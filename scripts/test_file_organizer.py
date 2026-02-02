import unittest
import tempfile
import shutil
from pathlib import Path
import sys
import os

# Add the scripts directory to the path so we can import our modules
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))

from sortIntoFoldersOfX import FileOrganizer, Result

class TestFileOrganizer(unittest.TestCase):
    
    def setUp(self):
        """Set up test environment with temporary directory and test files"""
        self.test_dir = Path(tempfile.mkdtemp())
        self.source_dir = self.test_dir / "source"
        self.source_dir.mkdir()
        
        # Create test files
        self.test_files = [
            "video1.mp4",
            "video2.mkv", 
            "video3.mp4",
            "movie1.mkv",
            "movie2.mp4",
            "movie3.mkv",
            "document.txt",  # Should be ignored
            "image.jpg"      # Should be ignored
        ]
        
        for file in self.test_files:
            (self.source_dir / file).touch()
        
        # Create subdirectory with more files
        sub_dir = self.source_dir / "subdir"
        sub_dir.mkdir()
        for i in range(3):
            (sub_dir / f"subvideo{i}.mp4").touch()
    
    def tearDown(self):
        """Clean up test environment"""
        shutil.rmtree(self.test_dir)
    
    def test_file_organizer_initialization(self):
        """Test FileOrganizer initializes correctly"""
        organizer = FileOrganizer(self.source_dir, 3)
        self.assertEqual(organizer.source_path, self.source_dir)
        self.assertEqual(organizer.files_per_folder, 3)
        self.assertEqual(organizer.file_counter, 0)
        self.assertEqual(organizer.folder_number, 1)
        self.assertEqual(len(organizer.file_and_folder_list), 0)
        self.assertEqual(len(organizer.errors), 0)
    
    def test_get_files_collects_supported_extensions(self):
        """Test that get_files only collects supported file types"""
        organizer = FileOrganizer(self.source_dir, 3)
        organizer.get_files()
        
        # Should only collect .mp4 and .mkv files (9 total: 6 in root + 3 in subdir)
        self.assertEqual(len(organizer.file_and_folder_list), 9)
        
        # Verify file extensions
        for file_info in organizer.file_and_folder_list:
            file_name = file_info['file']
            self.assertTrue(file_name.endswith(('.mp4', '.mkv')))
    
    def test_sort_files_by_date(self):
        """Test that files are sorted by date correctly"""
        organizer = FileOrganizer(self.source_dir, 3, FileOrganizer.SORT_BY_DATE)
        organizer.get_files()
        organizer.sort_files()
        
        # Check that files are sorted by date
        mod_times = [f['mod_time'] for f in organizer.file_and_folder_list]
        sorted_times = sorted(mod_times)
        self.assertEqual(mod_times, sorted_times)
    
    def test_sort_files_alphabetical(self):
        """Test that files are sorted alphabetically correctly"""
        organizer = FileOrganizer(self.source_dir, 3, FileOrganizer.SORT_ALPHABETICAL)
        organizer.get_files()
        organizer.sort_files()
        
        # Check that files are sorted alphabetically
        file_names = [f['file'] for f in organizer.file_and_folder_list]
        sorted_names = sorted(file_names)
        self.assertEqual(file_names, sorted_names)
    
    def test_organize_files_by_date(self):
        """Test file organization with date sorting"""
        organizer = FileOrganizer(self.source_dir, 2, FileOrganizer.SORT_BY_DATE)
        result = organizer.organize_files()
        
        # Check result
        self.assertTrue(result.success)
        self.assertEqual(result.files_moved, 9)
        self.assertEqual(result.files_failed, 0)
        self.assertEqual(result.folders_created, 5)  # 9 files / 2 per folder = 5 folders (last one with 1 file)
        
        # Check that folders were created
        folder1 = self.source_dir / "1 (2 Files)"
        folder2 = self.source_dir / "2 (2 Files)"
        folder3 = self.source_dir / "3 (2 Files)"
        folder4 = self.source_dir / "4 (2 Files)"
        
        self.assertTrue(folder1.exists())
        self.assertTrue(folder2.exists())
        self.assertTrue(folder3.exists())
        self.assertTrue(folder4.exists())
        
        # Check that files were moved (sorted by date - oldest files first)
        files_in_folder1 = list(folder1.glob("*"))
        self.assertEqual(len(files_in_folder1), 2)
        # Should contain the two oldest files (we can't predict exact names due to creation times)
        folder1_names = {f.name for f in files_in_folder1}
        self.assertEqual(len(folder1_names), 2)  # Just verify we got 2 files
    
    def test_organize_files_no_supported_files(self):
        """Test behavior when no supported files are found"""
        # Create directory with only unsupported files
        empty_dir = self.test_dir / "empty"
        empty_dir.mkdir()
        (empty_dir / "text.txt").touch()
        (empty_dir / "image.jpg").touch()
        
        organizer = FileOrganizer(empty_dir, 3)
        result = organizer.organize_files()
        
        # Should be successful but no files moved
        self.assertTrue(result.success)
        self.assertEqual(result.files_moved, 0)
        self.assertEqual(result.folders_created, 0)
    
    def test_organize_files_invalid_source_path(self):
        """Test behavior with invalid source path"""
        invalid_path = self.test_dir / "nonexistent"
        organizer = FileOrganizer(invalid_path, 3)
        
        # This should return a result with success=False rather than raising
        result = organizer.organize_files()
        self.assertFalse(result.success)
        self.assertGreater(len(result.errors), 0)
    
    def test_folder_name_template(self):
        """Test that folder name template works correctly"""
        organizer = FileOrganizer(self.source_dir, 3)
        
        # Test the template format
        template = organizer.FOLDER_NAME_TEMPLATE
        formatted = template.format(index=5, count=10)
        self.assertEqual(formatted, "5 (10 Files)")
    
    def test_result_class(self):
        """Test Result class initialization and defaults"""
        result = Result()
        self.assertFalse(result.success)
        self.assertEqual(result.files_moved, 0)
        self.assertEqual(result.files_failed, 0)
        self.assertEqual(result.folders_created, 0)
        self.assertEqual(len(result.errors), 0)

class TestUserInput(unittest.TestCase):
    """Test user input validation functions"""
    
    def test_input_validation(self):
        """Test that input validation works correctly"""
        # This would require mocking input() function
        # For now, we'll test the validation logic indirectly
        pass

if __name__ == '__main__':
    # Configure logging for tests
    import logging
    logging.basicConfig(level=logging.WARNING)  # Reduce noise during tests
    
    unittest.main()
