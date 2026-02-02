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

# Import constants from utils
from sorter.utils.constants import (
    FILE_TYPE_CATEGORIES, SORT_ALPHABETICAL, SORT_BY_DATE,
    FOLDER_NAME_TEMPLATE, MAX_FILES_PER_FOLDER_WARNING
)

# Import models
from sorter.core.models import OrganizationResult

# Import strategies
from sorter.strategies.factory import StrategyFactory

# Import metadata
from sorter.utils.metadata import MetadataManager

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
    

    def __init__(self, source_path, files_per_folder=None, sort_mode=SORT_ALPHABETICAL, file_type_category='1', enable_metadata=True):
        """Initialize the MediaFileOrganizer with configuration.
        
        Args:
            source_path (Path): Directory path containing files to organize
            files_per_folder (int): Maximum number of files per output folder (None for unlimited)
            sort_mode (str): Sorting mode ('alphabetical', 'date', 'size', 'file_type')
            file_type_category (str): File type category key from FILE_TYPE_CATEGORIES
            enable_metadata (bool): Whether to enable metadata extraction
        """
        self.source_path = source_path
        self.files_per_folder = files_per_folder
        self.sort_mode = sort_mode
        self.file_type_category = file_type_category
        self.extensions = FILE_TYPE_CATEGORIES[file_type_category]['extensions']
        self.enable_metadata = enable_metadata
        
        # Setup logging
        self.logger = self._setup_logger()
        
        # Track errors and statistics
        self.errors = []
        self.discovered_files = []
        
        # Initialize sorting strategy
        self._initialize_strategy()
        
        # Initialize metadata manager
        self._initialize_metadata_manager()
    
    def _initialize_strategy(self):
        """Initialize the appropriate sorting strategy based on sort_mode."""
        try:
            # Map sort_mode to strategy names
            strategy_mapping = {
                SORT_ALPHABETICAL: 'alphabetical',
                SORT_BY_DATE: 'date',
                'size': 'size',
                'file_type': 'file_type'
            }
            
            strategy_name = strategy_mapping.get(self.sort_mode, 'alphabetical')
            
            # Prepare configuration for strategy
            config = {}
            if strategy_name == 'alphabetical' and self.files_per_folder:
                config['files_per_folder'] = self.files_per_folder
            
            # Create strategy instance
            self.strategy = StrategyFactory.create_strategy(strategy_name, config)
            self.logger.info(f"Using {self.strategy.name} sorting strategy")
            
        except Exception as e:
            self.logger.error(f"Failed to initialize sorting strategy: {e}")
            # Fallback to alphabetical strategy
            self.strategy = StrategyFactory.create_strategy('alphabetical', 
                                                           {'files_per_folder': self.files_per_folder or 10})
    
    def _initialize_metadata_manager(self):
        """Initialize the metadata manager."""
        try:
            config = {
                'enable_metadata_extraction': self.enable_metadata,
                'enable_cache': True
            }
            self.metadata_manager = MetadataManager(config)
            
            if self.enable_metadata:
                self.logger.info("Metadata extraction enabled")
                
                # Log available extractors
                extractors_info = self.metadata_manager.get_available_extractors_info()
                available_extractors = [name for name, info in extractors_info.items() if info['is_available']]
                if available_extractors:
                    self.logger.info(f"Available metadata extractors: {', '.join(available_extractors)}")
                else:
                    self.logger.warning("No metadata extractors available")
            else:
                self.logger.info("Metadata extraction disabled")
                
        except Exception as e:
            self.logger.error(f"Failed to initialize metadata manager: {e}")
            # Create a dummy metadata manager that doesn't extract anything
            self.metadata_manager = MetadataManager({'enable_metadata_extraction': False})
        
    def _setup_logger(self):
        """Setup logger for the organizer instance."""
        logger = logging.getLogger(f"MediaFileOrganizer.{id(self)}")
        if not logger.handlers:
            handler = logging.StreamHandler()
            formatter = logging.Formatter('%(levelname)s: %(message)s')
            handler.setFormatter(formatter)
            logger.addHandler(handler)
            logger.setLevel(logging.INFO)
        return logger
        
    def discover_files(self):
        """Discover all supported files in the source directory and subdirectories.
        
        Scans the source directory recursively and collects metadata for all files
        with extensions matching the configured file type category.
        """
        self.discovered_files = []
        
        if not self.source_path.exists():
            self.logger.error(f"Source path does not exist: {self.source_path}")
            return
            
        if not self.source_path.is_dir():
            self.logger.error(f"Source path is not a directory: {self.source_path}")
            return
            
        self.logger.info(f"Scanning {self.source_path} for {FILE_TYPE_CATEGORIES[self.file_type_category]['name'].lower()}...")
        
        # Walk through directory tree
        for file_path in self.source_path.rglob('*'):
            if file_path.is_file() and file_path.suffix.lower() in self.extensions:
                try:
                    # Get file metadata
                    stat = file_path.stat()
                    file_info = {
                        'path': file_path.parent,
                        'file': file_path.name,
                        'size': stat.st_size,
                        'mod_time': datetime.fromtimestamp(stat.st_mtime),
                        'ext': file_path.suffix.lower()
                    }
                    
                    # Add metadata if enabled
                    if self.enable_metadata:
                        file_info = self.metadata_manager.enrich_file_info(file_info)
                    
                    self.discovered_files.append(file_info)
                    
                except (OSError, PermissionError) as e:
                    self.logger.warning(f"Cannot access {file_path}: {e}")
                    self.errors.append(f"Cannot access {file_path}: {e}")
        
        self.logger.info(f"Found {len(self.discovered_files)} files")
        
        # Log metadata summary if enabled
        if self.enable_metadata and self.discovered_files:
            metadata_summary = self.metadata_manager.get_metadata_summary(self.discovered_files)
            self.logger.info(f"Metadata summary: {metadata_summary['files_with_metadata']}/{metadata_summary['total_files']} files with metadata")
            
            if metadata_summary['files_with_errors'] > 0:
                self.logger.warning(f"{metadata_summary['files_with_errors']} files had metadata extraction errors")
        
    def sort_files(self):
        """Sort discovered files according to the configured strategy.
        
        Returns:
            list: Sorted list of file information dictionaries
        """
        if not self.discovered_files:
            self.discover_files()
            
        # Use the strategy to sort files
        sorted_files = self.strategy.sort_files(self.discovered_files)
        self.logger.info(f"Files sorted using {self.strategy.name} strategy")
        
        return sorted_files
        
    def organize_files_with_strategy(self):
        """Organize files using the configured strategy.
        
        Uses the strategy pattern to sort and group files, then creates folders
        and moves files according to the strategy's logic.
        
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
            
            # Sort files using strategy
            sorted_files = self.sort_files()
            
            # Group files using strategy
            file_groups = self.strategy.group_files(sorted_files)
            
            result = OrganizationResult()
            
            print(f"\n🚀 Starting organization of {len(sorted_files)} files...")
            print(f"📁 Strategy: {self.strategy.name}")
            print(f"📋 Description: {self.strategy.description}")
            print("="*60)
            
            # Process each file group
            for index, file_group in enumerate(file_groups, 1):
                if not file_group:
                    continue
                
                # Get folder name from strategy
                folder_name = self.strategy.get_folder_name(file_group, index)
                
                # Handle different folder structures
                if self.strategy.name == "Date-Based":
                    # Create nested folder structure for date-based
                    folder_parts = folder_name.split('/')
                    current_path = self.source_path
                    
                    for part in folder_parts:
                        current_path = current_path / part
                        if not current_path.exists():
                            try:
                                current_path.mkdir()
                                result.folders_created += 1
                                self.logger.debug(f"Created folder: {current_path}")
                            except Exception as e:
                                print(f"❌ Failed to create folder {part}: {e}")
                                self.logger.error(f"Failed to create folder {current_path}: {e}")
                                self.errors.append(f"Failed to create folder {folder_name}: {e}")
                                break
                    
                    # Use the full path for file operations
                    target_folder = current_path
                else:
                    # Create single folder for other strategies
                    target_folder = self.source_path / folder_name
                    
                    if not target_folder.exists():
                        try:
                            target_folder.mkdir()
                            result.folders_created += 1
                            self.logger.debug(f"Created folder: {target_folder}")
                        except Exception as e:
                            print(f"❌ Failed to create folder {folder_name}: {e}")
                            self.logger.error(f"Failed to create folder {target_folder}: {e}")
                            self.errors.append(f"Failed to create folder {folder_name}: {e}")
                            continue
                
                # Show folder header
                if self.strategy.name == "Date-Based":
                    date_info = file_group[0]['mod_time']
                    date_str = date_info.strftime("%Y-%m-%d")
                    print(f"📅 {date_str} ({len(file_group)} files)")
                else:
                    print(f"📁 {folder_name}")
                
                # Move files to target folder
                for file_info in file_group:
                    source_file = file_info['path'] / file_info['file']
                    dest_file = target_folder / file_info['file']
                    
                    try:
                        shutil.move(str(source_file), str(dest_file))
                        
                        # Clean output with FROM/TO indicators
                        file_name = file_info['file']
                        from_folder = source_file.parent.name
                        to_folder = target_folder.relative_to(self.source_path)
                        
                        print(f"   📄 {file_name}")
                        print(f"       FROM: {from_folder} → TO: {to_folder}")
                        
                        result.files_moved += 1
                        
                    except OSError as e:
                        print(f"   ❌ ERROR moving {file_info['file']}")
                        print(f"       FROM: {source_file.parent.name} → TO: {target_folder.name}")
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
            self.logger.error(f"Unexpected error during organization: {e}")
            result = OrganizationResult()
            result.success = False
            result.errors.append(f"Organization failed: {str(e)}")
            return result
    
    def organize_files_into_folders(self):
        """Organize discovered files into numbered folders with specified capacity.
        
        Creates numbered folders in the source directory and moves files into them
        according to the configured sorting mode and capacity limits.
        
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
            
            # Sort files according to configured mode
            sorted_files = self.sort_files()
            
            result = OrganizationResult()
            folder_count = 0
            files_in_current_folder = 0
            current_folder = None
            
            print(f"\n🚀 Starting organization of {len(sorted_files)} files...")
            print(f"📁 Target: {self.files_per_folder} files per folder")
            print("="*60)
            
            for file_info in sorted_files:
                # Create new folder if needed
                if current_folder is None or files_in_current_folder >= self.files_per_folder:
                    folder_count += 1
                    folder_name = FOLDER_NAME_TEMPLATE.format(index=folder_count, count=self.files_per_folder)
                    current_folder = self.source_path / folder_name
                    
                    # Create folder if it doesn't exist
                    if not current_folder.exists():
                        try:
                            current_folder.mkdir()
                            result.folders_created += 1
                            self.logger.debug(f"Created folder: {current_folder}")
                        except Exception as e:
                            print(f"❌ Failed to create folder {folder_name}: {e}")
                            self.logger.error(f"Failed to create folder {current_folder}: {e}")
                            self.errors.append(f"Failed to create folder {folder_name}: {e}")
                            continue
                    
                    files_in_current_folder = 0
                    print(f"\n📁 {folder_name}")
                
                # Move file to current folder
                source_file = file_info['path'] / file_info['file']
                dest_file = current_folder / file_info['file']
                
                try:
                    shutil.move(str(source_file), str(dest_file))
                    
                    # Clean output with FROM/TO indicators
                    file_name = file_info['file']
                    from_folder = source_file.parent.name
                    to_folder = current_folder.name
                    
                    print(f"   📄 {file_name}")
                    print(f"       FROM: {from_folder} → TO: {to_folder}")
                    
                    result.files_moved += 1
                    files_in_current_folder += 1
                    
                except OSError as e:
                    print(f"   ❌ ERROR moving {file_info['file']}")
                    print(f"       FROM: {source_file.parent.name} → TO: {current_folder.name}")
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
