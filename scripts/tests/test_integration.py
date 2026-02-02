"""
Integration tests for the complete Sorter system

Tests the interaction between all components: strategies, metadata extraction,
and file organization.
"""

import unittest
import tempfile
import shutil
import sys
from pathlib import Path
from datetime import datetime, timedelta

# Add the parent directory to the path so we can import sorter
sys.path.insert(0, str(Path(__file__).parent.parent))

from sorter.core.organizer import MediaFileOrganizer
from sorter.strategies.factory import StrategyFactory
from sorter.utils.metadata import MetadataExtractorFactory
from sorter.utils.constants import (
    SORT_ALPHABETICAL, SORT_BY_DATE, FILE_TYPE_CATEGORIES
)


class TestIntegration(unittest.TestCase):
    """Integration tests for the complete system."""
    
    def setUp(self):
        """Set up test environment with temporary directories and files."""
        self.test_dir = Path(tempfile.mkdtemp())
        self.source_dir = self.test_dir / "source"
        self.source_dir.mkdir()
        
        # Create test files of different types and sizes
        self.test_files = []
        
        # Create image files
        (self.source_dir / "image1.jpg").touch()
        (self.source_dir / "image2.png").touch()
        (self.source_dir / "zebra.jpg").touch()
        
        # Create video files
        (self.source_dir / "video1.mp4").touch()
        (self.source_dir / "video2.mkv").touch()
        (self.source_dir / "video3.avi").touch()
        
        # Create audio files
        (self.source_dir / "audio1.mp3").touch()
        (self.source_dir / "audio2.wav").touch()
        
        # Create document files
        (self.source_dir / "document1.pdf").touch()
        (self.source_dir / "document2.txt").write_text("Test document content")
        
        # Create files with different modification times
        base_time = datetime(2024, 1, 15, 10, 0, 0)
        for i, file_path in enumerate(self.source_dir.glob("*")):
            if file_path.is_file():
                # Set different modification times
                mod_time = base_time + timedelta(hours=i)
                file_path.touch()
                # Note: In a real test, you'd use os.utime to set modification times
                # For this test, we'll rely on the default times
    
    def tearDown(self):
        """Clean up test environment."""
        if self.test_dir.exists():
            shutil.rmtree(self.test_dir)
    
    def test_complete_workflow_with_metadata(self):
        """Test complete workflow with metadata extraction enabled."""
        organizer = MediaFileOrganizer(
            source_path=self.source_dir,
            files_per_folder=3,
            sort_mode=SORT_ALPHABETICAL,
            file_type_category='1',  # All files
            enable_metadata=True
        )
        
        # Discover files
        organizer.discover_files()
        
        # Verify files were discovered
        self.assertGreater(len(organizer.discovered_files), 0)
        
        # Verify metadata was extracted
        files_with_metadata = [f for f in organizer.discovered_files if 'metadata' in f]
        self.assertEqual(len(files_with_metadata), len(organizer.discovered_files))
        
        # Test organization
        result = organizer.organize_files_into_folders()
        
        self.assertTrue(result.success)
        self.assertGreater(result.files_moved, 0)
        self.assertGreater(result.folders_created, 0)
    
    def test_strategy_factory_integration(self):
        """Test strategy factory integration with organizer."""
        strategies = StrategyFactory.get_available_strategies()
        
        # Test that all strategies can be created
        for strategy_name in strategies.keys():
            try:
                if strategy_name == 'alphabetical':
                    strategy = StrategyFactory.create_strategy(strategy_name, {'files_per_folder': 5})
                else:
                    strategy = StrategyFactory.create_strategy(strategy_name)
                
                self.assertIsNotNone(strategy)
                self.assertTrue(hasattr(strategy, 'sort_files'))
                self.assertTrue(hasattr(strategy, 'group_files'))
                self.assertTrue(hasattr(strategy, 'get_folder_name'))
                
            except Exception as e:
                self.fail(f"Failed to create strategy {strategy_name}: {e}")
    
    def test_metadata_factory_integration(self):
        """Test metadata factory integration."""
        extractors = MetadataExtractorFactory.get_available_extractors()
        
        # Test that all extractors can be created
        for extractor_name in extractors.keys():
            try:
                extractor = MetadataExtractorFactory.create_extractor(extractor_name)
                self.assertIsNotNone(extractor)
                self.assertTrue(hasattr(extractor, 'extract_metadata'))
                self.assertTrue(hasattr(extractor, 'can_extract'))
                
            except Exception as e:
                self.fail(f"Failed to create extractor {extractor_name}: {e}")
    
    def test_all_sorting_strategies(self):
        """Test all sorting strategies with the organizer."""
        strategies_to_test = ['alphabetical', 'size', 'file_type']
        
        for strategy_name in strategies_to_test:
            with self.subTest(strategy=strategy_name):
                # Reset source directory
                if self.source_dir.exists():
                    shutil.rmtree(self.source_dir)
                self.source_dir.mkdir()
                
                # Recreate test files
                self.setUp()
                
                organizer = MediaFileOrganizer(
                    source_path=self.source_dir,
                    files_per_folder=3,
                    sort_mode=strategy_name,
                    file_type_category='1',
                    enable_metadata=False  # Disable for faster testing
                )
                
                result = organizer.organize_files_into_folders()
                
                self.assertTrue(result.success, f"Strategy {strategy_name} failed")
                self.assertGreater(result.files_moved, 0)
    
    def test_file_type_filtering(self):
        """Test file type filtering with different categories."""
        for category_key, category_info in FILE_TYPE_CATEGORIES.items():
            with self.subTest(category=category_key):
                # Reset source directory
                if self.source_dir.exists():
                    shutil.rmtree(self.source_dir)
                self.source_dir.mkdir()
                
                # Recreate test files
                self.setUp()
                
                organizer = MediaFileOrganizer(
                    source_path=self.source_dir,
                    files_per_folder=10,
                    sort_mode=SORT_ALPHABETICAL,
                    file_type_category=category_key,
                    enable_metadata=False
                )
                
                organizer.discover_files()
                
                # Verify only files of the correct type were discovered
                expected_extensions = category_info['extensions']
                for file_info in organizer.discovered_files:
                    self.assertIn(file_info['ext'], expected_extensions)
    
    def test_date_based_organization(self):
        """Test date-based organization."""
        organizer = MediaFileOrganizer(
            source_path=self.source_dir,
            files_per_folder=None,  # Not used for date organization
            sort_mode=SORT_BY_DATE,
            file_type_category='1',
            enable_metadata=False
        )
        
        result = organizer.organize_files_by_date()
        
        self.assertTrue(result.success)
        self.assertGreater(result.files_moved, 0)
        
        # Verify date-based folders were created
        date_folders = [d for d in self.source_dir.iterdir() if d.is_dir() and d.name.isdigit()]
        self.assertGreater(len(date_folders), 0)
    
    def test_error_handling_integration(self):
        """Test error handling across the integrated system."""
        # Test with non-existent directory
        organizer = MediaFileOrganizer(
            source_path=Path("/non/existent/path"),
            files_per_folder=5,
            sort_mode=SORT_ALPHABETICAL,
            file_type_category='1',
            enable_metadata=True
        )
        
        result = organizer.organize_files_into_folders()
        
        self.assertFalse(result.success)
        self.assertGreater(len(result.errors), 0)
    
    def test_metadata_extraction_with_all_file_types(self):
        """Test metadata extraction with all supported file types."""
        organizer = MediaFileOrganizer(
            source_path=self.source_dir,
            files_per_folder=10,
            sort_mode=SORT_ALPHABETICAL,
            file_type_category='1',
            enable_metadata=True
        )
        
        organizer.discover_files()
        
        # Verify metadata was extracted for all files
        for file_info in organizer.discovered_files:
            self.assertIn('metadata', file_info)
            metadata = file_info['metadata']
            
            # Check basic metadata fields
            self.assertIn('file_type', metadata)
            self.assertIn('extracted_at', metadata)
            self.assertIn('file_size', metadata)
            self.assertIn('file_extension', metadata)
            
            # Check for extraction errors
            if 'extraction_error' in metadata:
                self.assertIsNotNone(metadata['extraction_error'])
    
    def test_performance_with_many_files(self):
        """Test performance with a larger number of files."""
        # Count original files first
        original_files = list(self.source_dir.glob("*"))
        original_count = len([f for f in original_files if f.is_file()])
        
        # Create more test files
        for i in range(20):
            (self.source_dir / f"test_file_{i:03d}.txt").write_text(f"Content {i}")
        
        organizer = MediaFileOrganizer(
            source_path=self.source_dir,
            files_per_folder=5,
            sort_mode=SORT_ALPHABETICAL,
            file_type_category='1',
            enable_metadata=True
        )
        
        # This should complete without timeout
        result = organizer.organize_files_into_folders()
        
        self.assertTrue(result.success)
        self.assertEqual(result.files_moved, original_count + 20)  # Original files + new test files


if __name__ == '__main__':
    unittest.main()
