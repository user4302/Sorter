"""
Tests for metadata extraction system
"""

import unittest
import tempfile
import shutil
import sys
from pathlib import Path
from datetime import datetime

# Add the parent directory to the path so we can import sorter
sys.path.insert(0, str(Path(__file__).parent.parent))

from sorter.utils.metadata.factory import MetadataExtractorFactory
from sorter.utils.metadata.base import MetadataExtractor
from sorter.utils.metadata.image import ImageMetadataExtractor
from sorter.utils.metadata.video import VideoMetadataExtractor
from sorter.utils.metadata.audio import AudioMetadataExtractor
from sorter.utils.metadata.document import DocumentMetadataExtractor
from sorter.utils.metadata.manager import MetadataManager


class TestMetadataExtractorFactory(unittest.TestCase):
    """Test the metadata extractor factory."""
    
    def test_create_image_extractor(self):
        """Test creating image metadata extractor."""
        extractor = MetadataExtractorFactory.create_extractor('image')
        self.assertIsInstance(extractor, ImageMetadataExtractor)
    
    def test_create_video_extractor(self):
        """Test creating video metadata extractor."""
        extractor = MetadataExtractorFactory.create_extractor('video')
        self.assertIsInstance(extractor, VideoMetadataExtractor)
    
    def test_create_audio_extractor(self):
        """Test creating audio metadata extractor."""
        extractor = MetadataExtractorFactory.create_extractor('audio')
        self.assertIsInstance(extractor, AudioMetadataExtractor)
    
    def test_create_document_extractor(self):
        """Test creating document metadata extractor."""
        extractor = MetadataExtractorFactory.create_extractor('document')
        self.assertIsInstance(extractor, DocumentMetadataExtractor)
    
    def test_invalid_extractor_name(self):
        """Test that invalid extractor name raises error."""
        with self.assertRaises(ValueError):
            MetadataExtractorFactory.create_extractor('invalid_extractor')
    
    def test_get_available_extractors(self):
        """Test getting available extractors."""
        extractors = MetadataExtractorFactory.get_available_extractors()
        self.assertIn('image', extractors)
        self.assertIn('video', extractors)
        self.assertIn('audio', extractors)
        self.assertIn('document', extractors)
        
        # Check that each extractor has required info
        for extractor_name, info in extractors.items():
            self.assertIn('name', info)
            self.assertIn('supported_extensions', info)
            self.assertIn('priority', info)
            self.assertIn('is_available', info)
            self.assertIn('dependencies', info)


class TestImageMetadataExtractor(unittest.TestCase):
    """Test the image metadata extractor."""
    
    def setUp(self):
        """Set up test data."""
        self.extractor = ImageMetadataExtractor()
        self.test_dir = Path(tempfile.mkdtemp())
    
    def tearDown(self):
        """Clean up test directory."""
        if self.test_dir.exists():
            shutil.rmtree(self.test_dir)
    
    def test_can_extract_image_files(self):
        """Test that extractor can handle image files."""
        image_extensions = ['.jpg', '.jpeg', '.png', '.gif', '.bmp', '.tiff', '.webp']
        
        for ext in image_extensions:
            test_file = self.test_dir / f"test{ext}"
            test_file.touch()
            self.assertTrue(self.extractor.can_extract(test_file))
            test_file.unlink()
    
    def test_cannot_extract_non_image_files(self):
        """Test that extractor cannot handle non-image files."""
        non_image_extensions = ['.mp4', '.mp3', '.pdf', '.txt']
        
        for ext in non_image_extensions:
            test_file = self.test_dir / f"test{ext}"
            test_file.touch()
            self.assertFalse(self.extractor.can_extract(test_file))
            test_file.unlink()
    
    def test_extract_basic_metadata(self):
        """Test basic metadata extraction."""
        test_file = self.test_dir / "test.jpg"
        test_file.touch()
        
        metadata = self.extractor.extract_metadata(test_file)
        
        self.assertEqual(metadata['file_type'], 'image')
        self.assertIn('extracted_at', metadata)
        self.assertIn('file_size', metadata)
        self.assertIn('file_extension', metadata)
        self.assertIn('modification_time', metadata)
    
    def test_extractor_properties(self):
        """Test extractor properties."""
        self.assertEqual(self.extractor.name, "Image Metadata")
        self.assertIn('.jpg', self.extractor.supported_extensions)
        self.assertEqual(self.extractor.priority, 1)
        self.assertIsInstance(self.extractor.is_available(), bool)


class TestVideoMetadataExtractor(unittest.TestCase):
    """Test the video metadata extractor."""
    
    def setUp(self):
        """Set up test data."""
        self.extractor = VideoMetadataExtractor()
        self.test_dir = Path(tempfile.mkdtemp())
    
    def tearDown(self):
        """Clean up test directory."""
        if self.test_dir.exists():
            shutil.rmtree(self.test_dir)
    
    def test_can_extract_video_files(self):
        """Test that extractor can handle video files."""
        video_extensions = ['.mp4', '.mkv', '.avi', '.mov', '.wmv', '.flv', '.webm']
        
        for ext in video_extensions:
            test_file = self.test_dir / f"test{ext}"
            test_file.touch()
            self.assertTrue(self.extractor.can_extract(test_file))
            test_file.unlink()
    
    def test_cannot_extract_non_video_files(self):
        """Test that extractor cannot handle non-video files."""
        non_video_extensions = ['.jpg', '.mp3', '.pdf', '.txt']
        
        for ext in non_video_extensions:
            test_file = self.test_dir / f"test{ext}"
            test_file.touch()
            self.assertFalse(self.extractor.can_extract(test_file))
            test_file.unlink()
    
    def test_extract_basic_metadata(self):
        """Test basic metadata extraction."""
        test_file = self.test_dir / "test.mp4"
        test_file.touch()
        
        metadata = self.extractor.extract_metadata(test_file)
        
        self.assertEqual(metadata['file_type'], 'video')
        self.assertIn('extracted_at', metadata)
        self.assertIn('file_size', metadata)
        self.assertIn('file_extension', metadata)
        self.assertIn('modification_time', metadata)
    
    def test_extractor_properties(self):
        """Test extractor properties."""
        self.assertEqual(self.extractor.name, "Video Metadata")
        self.assertIn('.mp4', self.extractor.supported_extensions)
        self.assertEqual(self.extractor.priority, 2)
        self.assertIsInstance(self.extractor.is_available(), bool)


class TestAudioMetadataExtractor(unittest.TestCase):
    """Test the audio metadata extractor."""
    
    def setUp(self):
        """Set up test data."""
        self.extractor = AudioMetadataExtractor()
        self.test_dir = Path(tempfile.mkdtemp())
    
    def tearDown(self):
        """Clean up test directory."""
        if self.test_dir.exists():
            shutil.rmtree(self.test_dir)
    
    def test_can_extract_audio_files(self):
        """Test that extractor can handle audio files."""
        audio_extensions = ['.mp3', '.wav', '.flac', '.aac', '.ogg', '.wma', '.m4a']
        
        for ext in audio_extensions:
            test_file = self.test_dir / f"test{ext}"
            test_file.touch()
            self.assertTrue(self.extractor.can_extract(test_file))
            test_file.unlink()
    
    def test_cannot_extract_non_audio_files(self):
        """Test that extractor cannot handle non-audio files."""
        non_audio_extensions = ['.jpg', '.mp4', '.pdf', '.txt']
        
        for ext in non_audio_extensions:
            test_file = self.test_dir / f"test{ext}"
            test_file.touch()
            self.assertFalse(self.extractor.can_extract(test_file))
            test_file.unlink()
    
    def test_extract_basic_metadata(self):
        """Test basic metadata extraction."""
        test_file = self.test_dir / "test.mp3"
        test_file.touch()
        
        metadata = self.extractor.extract_metadata(test_file)
        
        self.assertEqual(metadata['file_type'], 'audio')
        self.assertIn('extracted_at', metadata)
        self.assertIn('file_size', metadata)
        self.assertIn('file_extension', metadata)
        self.assertIn('modification_time', metadata)
    
    def test_extractor_properties(self):
        """Test extractor properties."""
        self.assertEqual(self.extractor.name, "Audio Metadata")
        self.assertIn('.mp3', self.extractor.supported_extensions)
        self.assertEqual(self.extractor.priority, 3)
        self.assertIsInstance(self.extractor.is_available(), bool)


class TestDocumentMetadataExtractor(unittest.TestCase):
    """Test the document metadata extractor."""
    
    def setUp(self):
        """Set up test data."""
        self.extractor = DocumentMetadataExtractor()
        self.test_dir = Path(tempfile.mkdtemp())
    
    def tearDown(self):
        """Clean up test directory."""
        if self.test_dir.exists():
            shutil.rmtree(self.test_dir)
    
    def test_can_extract_document_files(self):
        """Test that extractor can handle document files."""
        document_extensions = ['.pdf', '.doc', '.docx', '.txt', '.rtf', '.odt']
        
        for ext in document_extensions:
            test_file = self.test_dir / f"test{ext}"
            test_file.touch()
            self.assertTrue(self.extractor.can_extract(test_file))
            test_file.unlink()
    
    def test_cannot_extract_non_document_files(self):
        """Test that extractor cannot handle non-document files."""
        non_document_extensions = ['.jpg', '.mp4', '.mp3']
        
        for ext in non_document_extensions:
            test_file = self.test_dir / f"test{ext}"
            test_file.touch()
            self.assertFalse(self.extractor.can_extract(test_file))
            test_file.unlink()
    
    def test_extract_basic_metadata(self):
        """Test basic metadata extraction."""
        test_file = self.test_dir / "test.txt"
        test_file.write_text("This is a test document.")
        
        metadata = self.extractor.extract_metadata(test_file)
        
        self.assertEqual(metadata['file_type'], 'document')
        self.assertIn('extracted_at', metadata)
        self.assertIn('file_size', metadata)
        self.assertIn('file_extension', metadata)
        self.assertIn('modification_time', metadata)
    
    def test_extract_text_file_metadata(self):
        """Test text file metadata extraction."""
        test_file = self.test_dir / "test.txt"
        test_content = "This is a test document with some content."
        test_file.write_text(test_content)
        
        metadata = self.extractor.extract_metadata(test_file)
        
        self.assertTrue(metadata.get('has_content', False))
        self.assertEqual(metadata['text_length'], len(test_content))
        self.assertEqual(metadata['word_count'], len(test_content.split()))
        self.assertEqual(metadata['character_count'], len(test_content))
    
    def test_extractor_properties(self):
        """Test extractor properties."""
        self.assertEqual(self.extractor.name, "Document Metadata")
        self.assertIn('.pdf', self.extractor.supported_extensions)
        self.assertEqual(self.extractor.priority, 4)
        self.assertTrue(self.extractor.is_available())


class TestMetadataManager(unittest.TestCase):
    """Test the metadata manager."""
    
    def setUp(self):
        """Set up test data."""
        self.manager = MetadataManager()
        self.test_dir = Path(tempfile.mkdtemp())
    
    def tearDown(self):
        """Clean up test directory."""
        if self.test_dir.exists():
            shutil.rmtree(self.test_dir)
    
    def test_enrich_file_info(self):
        """Test file info enrichment."""
        test_file = self.test_dir / "test.txt"
        test_file.write_text("Test content")
        
        file_info = {
            'path': self.test_dir,
            'file': 'test.txt',
            'size': 12,
            'mod_time': datetime.now(),
            'ext': '.txt'
        }
        
        enriched_info = self.manager.enrich_file_info(file_info)
        
        self.assertIn('metadata', enriched_info)
        self.assertEqual(enriched_info['metadata']['file_type'], 'document')
    
    def test_batch_enrich_files(self):
        """Test batch file enrichment."""
        # Create test files
        files = []
        for i in range(3):
            test_file = self.test_dir / f"test{i}.txt"
            test_file.write_text(f"Test content {i}")
            
            file_info = {
                'path': self.test_dir,
                'file': f'test{i}.txt',
                'size': 15,
                'mod_time': datetime.now(),
                'ext': '.txt'
            }
            files.append(file_info)
        
        enriched_files = self.manager.batch_enrich_files(files)
        
        self.assertEqual(len(enriched_files), 3)
        for file_info in enriched_files:
            self.assertIn('metadata', file_info)
            self.assertEqual(file_info['metadata']['file_type'], 'document')
    
    def test_get_metadata_summary(self):
        """Test metadata summary generation."""
        # Create test files
        files = []
        for i in range(3):
            test_file = self.test_dir / f"test{i}.txt"
            test_file.write_text(f"Test content {i}")
            
            file_info = {
                'path': self.test_dir,
                'file': f'test{i}.txt',
                'size': 15,
                'mod_time': datetime.now(),
                'ext': '.txt'
            }
            files.append(file_info)
        
        enriched_files = self.manager.batch_enrich_files(files)
        summary = self.manager.get_metadata_summary(enriched_files)
        
        self.assertEqual(summary['total_files'], 3)
        self.assertEqual(summary['files_with_metadata'], 3)
        self.assertEqual(summary['files_with_errors'], 0)
        self.assertIn('document', summary['file_types'])
    
    def test_cache_functionality(self):
        """Test cache functionality."""
        test_file = self.test_dir / "test.txt"
        test_file.write_text("Test content")
        
        file_info = {
            'path': self.test_dir,
            'file': 'test.txt',
            'size': 12,
            'mod_time': datetime.now(),
            'ext': '.txt'
        }
        
        # First enrichment (should cache)
        enriched_info1 = self.manager.enrich_file_info(file_info)
        
        # Second enrichment (should use cache)
        enriched_info2 = self.manager.enrich_file_info(file_info)
        
        # Check that metadata is the same (cached)
        self.assertEqual(enriched_info1['metadata'], enriched_info2['metadata'])
        
        # Check cache stats
        cache_stats = self.manager.get_cache_stats()
        self.assertTrue(cache_stats['cache_enabled'])
        self.assertEqual(cache_stats['cache_size'], 1)
        
        # Clear cache
        self.manager.clear_cache()
        cache_stats = self.manager.get_cache_stats()
        self.assertEqual(cache_stats['cache_size'], 0)


if __name__ == '__main__':
    unittest.main()
