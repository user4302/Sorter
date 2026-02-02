"""
Constants and configuration for Sorter

Contains all file extensions, sorting modes, and configuration
constants used throughout the application.
"""

# File extension constants
VIDEO_EXTENSIONS = ['.mp4', '.mkv', '.avi', '.mov', '.wmv', '.flv', '.webm']
AUDIO_EXTENSIONS = ['.mp3', '.wav', '.flac', '.aac', '.ogg', '.wma', '.m4a']
IMAGE_EXTENSIONS = ['.jpg', '.jpeg', '.png', '.gif', '.bmp', '.tiff', '.webp', '.svg']
DOCUMENT_EXTENSIONS = ['.pdf', '.doc', '.docx', '.txt', '.rtf', '.odt', '.xls', '.xlsx', '.ppt', '.pptx']
ARCHIVE_EXTENSIONS = ['.zip', '.rar', '.7z', '.tar', '.gz', '.bz2']

# Combined extensions
ALL_EXTENSIONS = VIDEO_EXTENSIONS + AUDIO_EXTENSIONS + IMAGE_EXTENSIONS + DOCUMENT_EXTENSIONS + ARCHIVE_EXTENSIONS

# File type categories
FILE_TYPE_CATEGORIES = {
    '1': {'name': 'All Files', 'extensions': ALL_EXTENSIONS},
    '2': {'name': 'Video Files Only', 'extensions': VIDEO_EXTENSIONS},
    '3': {'name': 'Audio Files Only', 'extensions': AUDIO_EXTENSIONS},
    '4': {'name': 'Image Files Only', 'extensions': IMAGE_EXTENSIONS},
    '5': {'name': 'Document Files Only', 'extensions': DOCUMENT_EXTENSIONS},
    '6': {'name': 'Archive Files Only', 'extensions': ARCHIVE_EXTENSIONS}
}

# Sorting mode constants
SORT_ALPHABETICAL = 'alphabetical'  # Sort files alphabetically by name
SORT_BY_DATE = 'date'  # Sort files by modification time (oldest first)

# Folder configuration
FOLDER_NAME_TEMPLATE = "{index} ({count} Files)"  # Template for folder names
MAX_FILES_PER_FOLDER_WARNING = 1000  # Threshold for warning about large folder capacity

# Size-based sorting categories (in bytes)
SIZE_CATEGORIES = {
    'small': {'max_size': 10 * 1024 * 1024, 'name': 'Small Files (<10MB)'},  # < 10MB
    'medium': {'max_size': 100 * 1024 * 1024, 'name': 'Medium Files (10-100MB)'},  # 10-100MB
    'large': {'max_size': 1024 * 1024 * 1024, 'name': 'Large Files (100MB-1GB)'},  # 100MB-1GB
    'huge': {'max_size': float('inf'), 'name': 'Huge Files (>1GB)'}  # > 1GB
}

# Video duration categories (in seconds)
VIDEO_DURATION_CATEGORIES = {
    'short': {'max_duration': 300, 'name': 'Short Clips (<5min)'},  # < 5 minutes
    'medium': {'max_duration': 1800, 'name': 'Medium Videos (5-30min)'},  # 5-30 minutes
    'long': {'max_duration': 3600, 'name': 'Long Videos (30min-1hr)'},  # 30-60 minutes
    'extended': {'max_duration': float('inf'), 'name': 'Extended Videos (>1hr)'}  # > 1 hour
}

# Image resolution categories
IMAGE_RESOLUTION_CATEGORIES = {
    'low': {'max_resolution': 640 * 480, 'name': 'Low Resolution (<640x480)'},
    'medium': {'max_resolution': 1920 * 1080, 'name': 'Medium Resolution (640x480-1920x1080)'},
    'high': {'max_resolution': 3840 * 2160, 'name': 'High Resolution (1920x1080-4K)'},
    'ultra': {'max_resolution': float('inf'), 'name': 'Ultra Resolution (>4K)'}
}

# Metadata extraction priorities
METADATA_EXTRACTION_PRIORITY = {
    'images': ['exif', 'filename', 'filedate'],
    'videos': ['duration', 'resolution', 'codec', 'filename', 'filedate'],
    'audio': ['id3', 'filename', 'filedate'],
    'documents': ['properties', 'filename', 'filedate']
}

__all__ = [
    'VIDEO_EXTENSIONS', 'AUDIO_EXTENSIONS', 'IMAGE_EXTENSIONS', 
    'DOCUMENT_EXTENSIONS', 'ARCHIVE_EXTENSIONS', 'ALL_EXTENSIONS',
    'FILE_TYPE_CATEGORIES', 'SORT_ALPHABETICAL', 'SORT_BY_DATE',
    'FOLDER_NAME_TEMPLATE', 'MAX_FILES_PER_FOLDER_WARNING',
    'SIZE_CATEGORIES', 'VIDEO_DURATION_CATEGORIES', 'IMAGE_RESOLUTION_CATEGORIES',
    'METADATA_EXTRACTION_PRIORITY'
]
