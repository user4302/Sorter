"""
Metadata extractors for Sorter

Contains various metadata extractors that can be used to extract
metadata from different file types (images, videos, audio, documents).
"""

from .base import MetadataExtractor
from .image import ImageMetadataExtractor
from .video import VideoMetadataExtractor
from .audio import AudioMetadataExtractor
from .document import DocumentMetadataExtractor
from .factory import MetadataExtractorFactory
from .manager import MetadataManager

__all__ = [
    'MetadataExtractor',
    'ImageMetadataExtractor',
    'VideoMetadataExtractor',
    'AudioMetadataExtractor',
    'DocumentMetadataExtractor',
    'MetadataExtractorFactory',
    'MetadataManager'
]
