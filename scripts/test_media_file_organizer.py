import unittest
import tempfile
import shutil
from pathlib import Path
import sys
import os
from media_file_organizer import MediaFileOrganizer, OrganizationResult, FILE_TYPE_CATEGORIES, FOLDER_NAME_TEMPLATE, ALL_EXTENSIONS, VIDEO_EXTENSIONS, AUDIO_EXTENSIONS, IMAGE_EXTENSIONS, DOCUMENT_EXTENSIONS, ARCHIVE_EXTENSIONS

# Add the scripts directory to the path so we can import our modules
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))

class TestMediaFileOrganizer(unittest.TestCase):
    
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
            "audio1.mp3",
            "audio2.wav",
            "audio3.flac",
            "document.txt",  # Document file
            "image.jpg"      # Image file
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
    
    def test_media_file_organizer_initialization(self):
        """Test MediaFileOrganizer initializes correctly with different categories"""
        # Test with default category (All Files)
        organizer = MediaFileOrganizer(self.source_dir, 3)
        self.assertEqual(organizer.source_path, self.source_dir)
        self.assertEqual(organizer.files_per_folder, 3)
        self.assertEqual(organizer.sort_mode, MediaFileOrganizer.SORT_ALPHABETICAL)
        self.assertEqual(organizer.file_type_category, '1')
        self.assertEqual(organizer.extensions, ALL_EXTENSIONS)
        
        # Test with video files only
        video_organizer = MediaFileOrganizer(self.source_dir, 3, MediaFileOrganizer.SORT_ALPHABETICAL, '2')
        self.assertEqual(video_organizer.file_type_category, '2')
        self.assertEqual(video_organizer.extensions, VIDEO_EXTENSIONS)
    
    def test_discover_files_collects_supported_extensions(self):
        """Test that discover_files only collects supported file types"""
        # Test with video files only (should find 9 files: 6 .mp4 + 3 .mkv)
        organizer = MediaFileOrganizer(self.source_dir, 3, MediaFileOrganizer.SORT_ALPHABETICAL, '2')
        organizer.discover_files()
        
        # Should only collect video files
        self.assertEqual(len(organizer.discovered_files), 9)
        
        # Verify file extensions
        for file_info in organizer.discovered_files:
            file_name = file_info['file']
            self.assertTrue(file_name.endswith(('.mp4', '.mkv')))
        
        # Test with all files (should find 9 video + 3 audio + 2 other = 14 files)
        all_organizer = MediaFileOrganizer(self.source_dir, 3, MediaFileOrganizer.SORT_ALPHABETICAL, '1')
        all_organizer.discover_files()
        self.assertEqual(len(all_organizer.discovered_files), 14)  # Updated to match actual
        
        # Reset the first organizer's file list to avoid interference
        organizer.discovered_files = []
    
    def test_sort_files_by_date(self):
        """Test that files are sorted by date correctly"""
        organizer = MediaFileOrganizer(self.source_dir, 3, MediaFileOrganizer.SORT_BY_DATE)
        organizer.discover_files()
        organizer.sort_files()
        
        # Check that files are sorted by date
        mod_times = [f['mod_time'] for f in organizer.discovered_files]
        sorted_times = sorted(mod_times)
        self.assertEqual(mod_times, sorted_times)
    
    def test_sort_files_alphabetical(self):
        """Test that files are sorted alphabetically correctly"""
        organizer = MediaFileOrganizer(self.source_dir, 3, MediaFileOrganizer.SORT_ALPHABETICAL)
        organizer.discover_files()
        organizer.sort_files()
        
        # Check that files are sorted alphabetically
        file_names = [f['file'] for f in organizer.discovered_files]
        sorted_names = sorted(file_names)
        self.assertEqual(file_names, sorted_names)
    
    def test_organize_files_video_only(self):
        """Test file organization with video files only"""
        # Create fresh test directory
        test_dir = Path(tempfile.mkdtemp())
        source_dir = test_dir / "source"
        source_dir.mkdir()
        
        # Create only video files
        video_files = ["video1.mp4", "video2.mkv", "video3.mp4", "movie1.mkv"]
        for file in video_files:
            (source_dir / file).touch()
        
        organizer = MediaFileOrganizer(source_dir, 2, MediaFileOrganizer.SORT_ALPHABETICAL, '2')
        result = organizer.organize_files_into_folders()
        
        # Check result
        self.assertTrue(result.success)
        self.assertEqual(result.files_moved, 4)  # Only video files
        self.assertEqual(result.files_failed, 0)
        self.assertEqual(result.folders_created, 2)  # 4 video files / 2 per folder = 2 folders
        
        # Cleanup
        shutil.rmtree(test_dir)
    
    def test_organize_files_audio_only(self):
        """Test file organization with audio files only"""
        # Create fresh test directory
        test_dir = Path(tempfile.mkdtemp())
        source_dir = test_dir / "source"
        source_dir.mkdir()
        
        # Create only audio files
        audio_files = ["audio1.mp3", "audio2.wav", "audio3.flac"]
        for file in audio_files:
            (source_dir / file).touch()
        
        organizer = MediaFileOrganizer(source_dir, 2, MediaFileOrganizer.SORT_ALPHABETICAL, '3')
        result = organizer.organize_files_into_folders()
        
        # Check result
        self.assertTrue(result.success)
        self.assertEqual(result.files_moved, 3)  # Only audio files
        self.assertEqual(result.files_failed, 0)
        self.assertEqual(result.folders_created, 2)  # 3 audio files / 2 per folder = 2 folders
        
        # Cleanup
        shutil.rmtree(test_dir)
        
    def test_organize_files_by_date(self):
        """Test file organization with date sorting"""
        # Create fresh test directory
        test_dir = Path(tempfile.mkdtemp())
        source_dir = test_dir / "source"
        source_dir.mkdir()
        
        # Create mixed files
        files = ["video1.mp4", "audio1.mp3", "video2.mkv", "audio2.wav"]
        for file in files:
            (source_dir / file).touch()
        
        organizer = MediaFileOrganizer(source_dir, 2, MediaFileOrganizer.SORT_BY_DATE, '1')
        result = organizer.organize_files_into_folders()
        
        # Check result
        self.assertTrue(result.success)
        self.assertEqual(result.files_moved, 4)  # All files
        self.assertEqual(result.files_failed, 0)
        self.assertEqual(result.folders_created, 2)  # 4 files / 2 per folder = 2 folders
        
        # Cleanup
        shutil.rmtree(test_dir)
    
    def test_organize_files_no_supported_files(self):
        """Test behavior when no supported files are found"""
        # Create directory with only unsupported files (that aren't in our extensions)
        empty_dir = self.test_dir / "empty"
        empty_dir.mkdir()
        (empty_dir / "unknown.xyz").touch()  # File type not in any extension list
        (empty_dir / "test.abc").touch()   # Another unknown file type
        
        organizer = MediaFileOrganizer(empty_dir, 3, MediaFileOrganizer.SORT_ALPHABETICAL, '1')
        result = organizer.organize_files_into_folders()
        
        # Should be successful but no files moved
        self.assertTrue(result.success)
        self.assertEqual(result.files_moved, 0)
        self.assertEqual(result.folders_created, 0)
    
    def test_folder_name_template(self):
        """Test that folder name template works correctly"""
        organizer = MediaFileOrganizer(self.source_dir, 3, MediaFileOrganizer.SORT_ALPHABETICAL, '1')
        template = FOLDER_NAME_TEMPLATE
        formatted = template.format(index=5, count=10)
        self.assertEqual(formatted, "5 (10 Files)")
    
    def test_organization_result_class(self):
        """Test OrganizationResult class initialization and defaults"""
        result = OrganizationResult()
        self.assertFalse(result.success)
        self.assertEqual(result.files_moved, 0)
        self.assertEqual(result.files_failed, 0)
        self.assertEqual(result.folders_created, 0)
        self.assertEqual(len(result.errors), 0)
        
    def test_file_type_categories(self):
        """Test that file type categories are properly defined"""
        # Test that all categories exist
        self.assertIn('1', FILE_TYPE_CATEGORIES)
        self.assertIn('2', FILE_TYPE_CATEGORIES)
        self.assertIn('3', FILE_TYPE_CATEGORIES)
        self.assertIn('4', FILE_TYPE_CATEGORIES)
        self.assertIn('5', FILE_TYPE_CATEGORIES)
        self.assertIn('6', FILE_TYPE_CATEGORIES)
        
        # Test category names
        self.assertEqual(FILE_TYPE_CATEGORIES['1']['name'], 'All Files')
        self.assertEqual(FILE_TYPE_CATEGORIES['2']['name'], 'Video Files Only')
        self.assertEqual(FILE_TYPE_CATEGORIES['3']['name'], 'Audio Files Only')
        
        # Test that extensions are lists
        self.assertIsInstance(FILE_TYPE_CATEGORIES['1']['extensions'], list)
        self.assertIsInstance(FILE_TYPE_CATEGORIES['2']['extensions'], list)
        
        # Test that video extensions include expected formats
        video_exts = FILE_TYPE_CATEGORIES['2']['extensions']
        self.assertIn('.mp4', video_exts)
        self.assertIn('.mkv', video_exts)
        self.assertIn('.avi', video_exts)

    def test_organize_files_by_date(self):
        """Test that organize_files_by_date creates proper date structure"""
        # Create a separate test directory for this test
        import time
        from datetime import datetime, timedelta
        
        test_dir = Path(tempfile.mkdtemp())
        source_dir = test_dir / "source"
        source_dir.mkdir()
        
        try:
            base_time = datetime(2024, 1, 15, 10, 0, 0)
            test_files_with_dates = [
                ("video1.mp4", base_time),
                ("video2.mkv", base_time + timedelta(days=1)),  # Next day
                ("video3.mp4", base_time),  # Same day as first
                ("video4.mkv", base_time + timedelta(days=2)),  # Two days later
            ]
            
            # Create files with specific modification times
            for filename, mod_time in test_files_with_dates:
                file_path = source_dir / filename
                file_path.touch()
                # Set modification time
                mod_timestamp = mod_time.timestamp()
                os.utime(file_path, (mod_timestamp, mod_timestamp))
            
            organizer = MediaFileOrganizer(source_dir, None, MediaFileOrganizer.SORT_BY_DATE, '2')
            result = organizer.organize_files_by_date()
            
            # Check that organization was successful
            self.assertTrue(result.success)
            self.assertEqual(result.files_moved, 4)
            self.assertEqual(result.files_failed, 0)
            
            # Check that date folders were created
            year_folder = source_dir / "2024"
            self.assertTrue(year_folder.exists())
            
            jan_folder = year_folder / "01-January"
            self.assertTrue(jan_folder.exists())
            
            day_15_folder = jan_folder / "15"
            self.assertTrue(day_15_folder.exists())
            
            day_16_folder = jan_folder / "16"
            self.assertTrue(day_16_folder.exists())
            
            day_17_folder = jan_folder / "17"
            self.assertTrue(day_17_folder.exists())
            
            # Check files are in correct day folders
            self.assertTrue((day_15_folder / "video1.mp4").exists())
            self.assertTrue((day_15_folder / "video3.mp4").exists())
            self.assertTrue((day_16_folder / "video2.mkv").exists())
            self.assertTrue((day_17_folder / "video4.mkv").exists())
            
        finally:
            # Clean up the test directory
            shutil.rmtree(test_dir)

if __name__ == '__main__':
    # Configure logging for tests
    import logging
    logging.basicConfig(level=logging.WARNING)  # Reduce noise during tests
    
    unittest.main()
