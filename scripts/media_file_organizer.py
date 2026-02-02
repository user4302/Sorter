"""
Media File Organizer - Core Library

This module contains the MediaFileOrganizer class and related components
for organizing media files into numbered folders. This is the core library
that can be imported and used in other applications.
"""

import os.path
from os import path
import shutil
import logging
from pathlib import Path
from datetime import datetime

# Configuration constants for file organization
VIDEO_EXTENSIONS = ['.mp4', '.mkv', '.avi', '.mov', '.wmv', '.flv', '.webm']
AUDIO_EXTENSIONS = ['.mp3', '.wav', '.flac', '.aac', '.ogg', '.wma', '.m4a']
IMAGE_EXTENSIONS = ['.jpg', '.jpeg', '.png', '.gif', '.bmp', '.tiff', '.webp', '.svg']
DOCUMENT_EXTENSIONS = ['.pdf', '.doc', '.docx', '.txt', '.rtf', '.odt', '.xls', '.xlsx', '.ppt', '.pptx']
ARCHIVE_EXTENSIONS = ['.zip', '.rar', '.7z', '.tar', '.gz', '.bz2']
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

FOLDER_NAME_TEMPLATE = "{index} ({count} Files)"  # Template for folder names
MAX_FILES_PER_FOLDER_WARNING = 1000  # Threshold for warning about large folder capacity

class MediaFileOrganizer:
    """Advanced class for organizing media files into numbered folders.
    
    This class handles the discovery, sorting, and organization of media files
    into numbered folders with specified capacity. Supports both alphabetical
    and date-based sorting modes with flexible file type filtering.
    
    This is the core library class that can be imported and used in other applications.
    
    Attributes:
        VIDEO_EXTENSIONS: List of video file extensions
        AUDIO_EXTENSIONS: List of audio file extensions
        IMAGE_EXTENSIONS: List of image file extensions
        DOCUMENT_EXTENSIONS: List of document file extensions
        ARCHIVE_EXTENSIONS: List of archive file extensions
        ALL_EXTENSIONS: List of all supported file extensions
        FILE_TYPE_CATEGORIES: Dictionary of file type categories with extensions
        FOLDER_NAME_TEMPLATE: Template string for naming output folders
        MAX_FILES_PER_FOLDER_WARNING: Warning threshold for folder capacity
        SORT_ALPHABETICAL: Constant for alphabetical sorting mode
        SORT_BY_DATE: Constant for date-based sorting mode
    """
    
    
    # Sorting mode constants
    SORT_ALPHABETICAL = 'alphabetical'  # Sort files alphabetically by name
    SORT_BY_DATE = 'date'  # Sort files by modification time (oldest first)

    def __init__(self, source_path, files_per_folder, sort_mode=SORT_ALPHABETICAL, file_type_category='1'):
        """Initialize the MediaFileOrganizer with configuration.
        
        Args:
            source_path (Path): Directory path containing files to organize
            files_per_folder (int): Maximum number of files per output folder
            sort_mode (str): Sorting mode ('alphabetical' or 'date')
            file_type_category (str): File type category key from FILE_TYPE_CATEGORIES
        """
        self.source_path = source_path
        self.files_per_folder = files_per_folder
        self.sort_mode = sort_mode
        self.file_type_category = file_type_category
        self.extensions = FILE_TYPE_CATEGORIES[file_type_category]['extensions']
        
        # Runtime state variables
        self.file_counter = 0  # Counter for files in current folder
        self.folder_number = 1  # Current folder number for naming
        self.discovered_files = []  # List of discovered files with metadata
        self.errors = []  # List of errors encountered during processing
        
        # Setup logging for this instance
        self.logger = self._setup_logger()
    
    def _setup_logger(self):
        """Configure and return a logger instance for this organizer.
        
        Returns:
            logging.Logger: Configured logger with unique name and console handler
        """
        # Create unique logger name using instance ID to avoid conflicts
        logger = logging.getLogger(f"{__name__}.{id(self)}")
        logger.setLevel(logging.WARNING)
        
        # Add console handler if not already present
        if not logger.handlers:
            handler = logging.StreamHandler()
            formatter = logging.Formatter('%(levelname)s: %(message)s')
            handler.setFormatter(formatter)
            logger.addHandler(handler)
        
        return logger

    def discover_files(self):
        """Discover and collect all supported files from the source directory.
        
        Recursively walks through the source directory and collects all files
        with supported extensions, along with their metadata including modification time.
        
        Returns:
            List[Dict]: List of file information dictionaries
            
        Raises:
            Exception: If directory scanning encounters an error
        """
        try:
            # Recursively walk through source directory
            for path, subdirs, files in os.walk(self.source_path):
                files.sort()  # Sort for consistent processing order
                
                # Process each file in current directory
                for file in files:
                    # Check if file has supported extension
                    if any(file.endswith(ext) for ext in self.extensions):
                        file_path = Path(path) / file
                        
                        # Get file modification time for date sorting
                        mod_time = datetime.fromtimestamp(file_path.stat().st_mtime)
                        
                        # Store file info with metadata
                        self.discovered_files.append({
                            'path': Path(path),  # Parent directory path
                            'file': file,  # Filename
                            'mod_time': mod_time  # Modification timestamp
                        })
            
            self.logger.info(f"Found {len(self.discovered_files)} files to organize")
            return self.discovered_files
        except Exception as e:
            self.logger.error(f"Error scanning directory {self.source_path}: {e}")
            raise

    def sort_files(self):
        """Sort the discovered files based on the selected sorting mode.
        
        Sorts files either alphabetically by filename or by modification time
        (oldest first) depending on the configured sort_mode.
        """
        if self.sort_mode == self.SORT_BY_DATE:
            # Sort by modification time (oldest files first)
            self.discovered_files.sort(key=lambda x: x['mod_time'])
            self.logger.debug("Sorted files by date (oldest to newest)")
        else:
            # Sort alphabetically by filename (default behavior)
            self.discovered_files.sort(key=lambda k: k['file'])
            self.logger.debug("Sorted files alphabetically")

    def organize_files_into_folders(self):
        """Organize the sorted files into numbered folders.
        
        Creates output folders with specified capacity and moves files into them.
        Handles errors and logging throughout the process.
        
        Returns:
            OrganizationResult: Object containing organization results and errors
        """
        try:
            # Validate source path first
            if not self.source_path.exists():
                result = OrganizationResult()
                result.success = False
                result.errors.append(f"Source path does not exist: {self.source_path}")
                return result
            elif not self.source_path.is_dir():
                result = OrganizationResult()
                result.success = False
                result.errors.append(f"Source path must be a directory: {self.source_path}")
                return result
                
            self.discover_files()
            self.sort_files()
            
            if not self.discovered_files:
                self.logger.warning("No supported files found")
                result = OrganizationResult()
                result.success = True  # No files to organize is not an error
                return result
            
            result = OrganizationResult()
            
            print(f"\n🚀 Starting organization of {len(self.discovered_files)} files...")
            print(f"📁 Target: {self.files_per_folder} files per folder")
            print("="*60)
            
            # Track current folder for output formatting
            current_folder = None
            
            for file_info in self.discovered_files:
                new_directory = self.source_path / FOLDER_NAME_TEMPLATE.format(index=self.folder_number, count=self.files_per_folder)
                
                # Show folder name once when it changes
                folder_name = f"Folder {self.folder_number}"
                if current_folder != folder_name:
                    if current_folder is not None:  # Add separator between folders
                        print()
                    print(f"📁 {folder_name}")
                    current_folder = folder_name
                
                if not new_directory.exists():
                    try:
                        new_directory.mkdir()
                        result.folders_created += 1
                        self.logger.debug(f"Created folder: {new_directory}")
                    except Exception as e:
                        print(f"❌ Failed to create folder {new_directory.name}: {e}")
                        self.logger.error(f"Failed to create folder {new_directory}: {e}")
                        continue

                source_file = file_info['path'] / file_info['file']
                dest_file = new_directory / file_info['file']

                try:
                    shutil.move(str(source_file), str(dest_file))
                    
                    # Clean output with FROM/TO indicators
                    file_name = file_info['file']
                    from_folder = source_file.parent.name
                    to_folder = new_directory.name
                    
                    print(f"   📄 {file_name}")
                    print(f"       FROM: {from_folder} → TO: {to_folder}")
                    
                    result.files_moved += 1
                except OSError as e:
                    print(f"   ❌ ERROR moving {file_info['file']}")
                    print(f"       FROM: {source_file.parent.name} → TO: {new_directory.name}")
                    print(f"       ⚠️  {e}")
                    
                    self.errors.append(f"Failed to move {file_info['file']}: {e}")
                    result.files_failed += 1

                self.file_counter += 1
                if self.file_counter == self.files_per_folder:
                    self.folder_number += 1
                    self.file_counter = 0

            result.success = len(self.errors) == 0
            result.errors.extend(self.errors)  # Copy errors to result
            
            # Print summary table
            print("\n" + "="*60)
            print("📊 ORGANIZATION SUMMARY")
            print("="*60)
            print(f"✅ Files moved successfully: {result.files_moved}")
            print(f"❌ Files failed to move:    {result.files_failed}")
            print(f"📁 Folders created:        {result.folders_created}")
            print(f"🎯 Success rate:           {result.files_moved/(result.files_moved + result.files_failed)*100:.1f}%" if (result.files_moved + result.files_failed) > 0 else "🎯 Success rate:           100.0%")
            print("="*60)
            
            if result.files_failed > 0:
                print(f"\n⚠️  {result.files_failed} files failed to move. Check the errors above.")
            
            # Logger disabled to avoid duplicate output - using print statements only
            return result
            
        except Exception as e:
            self.logger.error(f"Unexpected error during organization: {e}")
            result = OrganizationResult()
            result.success = False
            result.errors.append(f"Organization failed: {str(e)}")
            return result

    def organize_files_by_date(self):
        """Organize files into date-based folder structure (Year/Month/Day).
        
        Creates a hierarchical folder structure based on file modification dates:
        - Year folder (e.g., "2024")
        - Month folder (e.g., "01-January") 
        - Day folder (e.g., "15")
        Files are placed in their corresponding day folders.
        
        Returns:
            OrganizationResult: Object containing organization results and errors
        """
        try:
            # Validate source path first
            if not self.source_path.exists():
                result = OrganizationResult()
                result.success = False
                result.errors.append(f"Source path does not exist: {self.source_path}")
                return result
            elif not self.source_path.is_dir():
                result = OrganizationResult()
                result.success = False
                result.errors.append(f"Source path must be a directory: {self.source_path}")
                return result
                
            self.discover_files()
            
            if not self.discovered_files:
                self.logger.warning("No supported files found")
                result = OrganizationResult()
                result.success = True  # No files to organize is not an error
                return result
            
            result = OrganizationResult()
            
            print(f"\n🚀 Starting date organization of {len(self.discovered_files)} files...")
            print(f"📁 Structure: Year/Month/Day")
            print("="*60)
            
            # Group files by date
            date_groups = {}
            for file_info in self.discovered_files:
                mod_time = file_info['mod_time']
                year = mod_time.year
                month = mod_time.month
                day = mod_time.day
                
                date_key = (year, month, day)
                if date_key not in date_groups:
                    date_groups[date_key] = []
                date_groups[date_key].append(file_info)
            
            # Sort dates chronologically
            sorted_dates = sorted(date_groups.keys())
            
            # Process each date group
            for year, month, day in sorted_dates:
                files_in_date = date_groups[(year, month, day)]
                
                # Create folder names
                year_folder = self.source_path / str(year)
                month_names = ["January", "February", "March", "April", "May", "June",
                              "July", "August", "September", "October", "November", "December"]
                month_folder = year_folder / f"{month:02d}-{month_names[month-1]}"
                day_folder = month_folder / f"{day:02d}"
                
                # Show date header
                date_str = f"{year}-{month:02d}-{day:02d}"
                print(f"📅 {date_str} ({len(files_in_date)} files)")
                
                # Create directory structure if needed
                for folder_path in [year_folder, month_folder, day_folder]:
                    if not folder_path.exists():
                        try:
                            folder_path.mkdir()
                            result.folders_created += 1
                            self.logger.debug(f"Created folder: {folder_path}")
                        except Exception as e:
                            print(f"❌ Failed to create folder {folder_path.name}: {e}")
                            self.logger.error(f"Failed to create folder {folder_path}: {e}")
                            continue
                
                # Move files to day folder
                for file_info in files_in_date:
                    source_file = file_info['path'] / file_info['file']
                    dest_file = day_folder / file_info['file']

                    try:
                        shutil.move(str(source_file), str(dest_file))
                        
                        # Clean output with FROM/TO indicators
                        file_name = file_info['file']
                        from_folder = source_file.parent.name
                        to_folder = day_folder.relative_to(self.source_path)
                        
                        print(f"   📄 {file_name}")
                        print(f"       FROM: {from_folder} → TO: {to_folder}")
                        
                        result.files_moved += 1
                    except OSError as e:
                        print(f"   ❌ ERROR moving {file_info['file']}")
                        print(f"       FROM: {source_file.parent.name} → TO: {day_folder.name}")
                        print(f"       ⚠️  {e}")
                        
                        self.errors.append(f"Failed to move {file_info['file']}: {e}")
                        result.files_failed += 1

            result.success = len(self.errors) == 0
            result.errors.extend(self.errors)  # Copy errors to result
            
            # Print summary table
            print("\n" + "="*60)
            print("📊 ORGANIZATION SUMMARY")
            print("="*60)
            print(f"✅ Files moved successfully: {result.files_moved}")
            print(f"❌ Files failed to move:    {result.files_failed}")
            print(f"📁 Folders created:        {result.folders_created}")
            print(f"🎯 Success rate:           {result.files_moved/(result.files_moved + result.files_failed)*100:.1f}%" if (result.files_moved + result.files_failed) > 0 else "🎯 Success rate:           100.0%")
            print("="*60)
            
            if result.files_failed > 0:
                print(f"\n⚠️  {result.files_failed} files failed to move. Check the errors above.")
            
            return result
            
        except Exception as e:
            self.logger.error(f"Unexpected error during date organization: {e}")
            result = OrganizationResult()
            result.success = False
            result.errors.append(f"Date organization failed: {str(e)}")
            return result

class OrganizationResult:
    """Data class to store organization operation results.
    
    Contains information about the success of the operation, number of files
    processed, and any errors encountered.
    
    Attributes:
        success (bool): Whether the operation completed without errors
        files_moved (int): Number of files successfully moved
        files_failed (int): Number of files that failed to move
        folders_created (int): Number of output folders created
        errors (list): List of error messages encountered
    """
    
    def __init__(self):
        """Initialize OrganizationResult with default values."""
        self.success = False  # Operation success status
        self.files_moved = 0  # Count of successfully moved files
        self.files_failed = 0  # Count of failed file moves
        self.folders_created = 0  # Count of created folders
        self.errors = []  # List of error messages
