"""
Utilities for Sorter

Contains configuration constants and metadata extraction utilities.
"""

from .constants import *
from .metadata import MetadataExtractorFactory

__all__ = [
    # Constants
    'VIDEO_EXTENSIONS', 'AUDIO_EXTENSIONS', 'IMAGE_EXTENSIONS', 
    'DOCUMENT_EXTENSIONS', 'ARCHIVE_EXTENSIONS', 'ALL_EXTENSIONS',
    'FILE_TYPE_CATEGORIES', 'SORT_ALPHABETICAL', 'SORT_BY_DATE',
    'FOLDER_NAME_TEMPLATE', 'MAX_FILES_PER_FOLDER_WARNING',
    'SIZE_CATEGORIES', 'VIDEO_DURATION_CATEGORIES', 'IMAGE_RESOLUTION_CATEGORIES',
    'METADATA_EXTRACTION_PRIORITY',
    
    # Metadata
    'MetadataExtractorFactory'
]
