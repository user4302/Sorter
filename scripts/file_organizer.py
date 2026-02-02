import os
import shutil
import logging
from pathlib import Path
from typing import List, Dict, Optional
from dataclasses import dataclass

# Configuration constants for file organization
SUPPORTED_EXTENSIONS = ['.mp4', '.mkv']  # Default video file extensions to process
FOLDER_NAME_TEMPLATE = "{index} ({count} Files)"  # Template for naming output folders
MAX_FILES_PER_FOLDER_WARNING = 1000  # Threshold for warning about large folder capacity

@dataclass
class OrganizationResult:
    """Data class to store organization operation results.
    
    Contains information about the success of the operation, number of files
    processed, and any errors encountered.
    
    Attributes:
        success (bool): Whether the operation completed without errors
        files_moved (int): Number of files successfully moved
        files_failed (int): Number of files that failed to move
        errors (List[str]): List of error messages encountered
        folders_created (int): Number of output folders created
    """
    success: bool  # Operation success status
    files_moved: int  # Count of successfully moved files
    files_failed: int  # Count of failed file moves
    errors: List[str]  # List of error messages
    folders_created: int  # Count of created folders

class FileOrganizer:
    """Advanced class for organizing files into numbered folders.
    
    This class provides a more flexible and configurable approach to file organization
    with support for custom extensions, folder templates, and comprehensive error handling.
    Designed for use in larger applications or when more customization is needed.
    
    Attributes:
        source_path (Path): Directory path containing files to organize
        files_per_folder (int): Maximum number of files per output folder
        extensions (List[str]): List of supported file extensions
        folder_template (str): Template string for naming output folders
        logger (logging.Logger): Logger instance for operation tracking
    """
    
    def __init__(self, source_path: Path, files_per_folder: int, 
                 extensions: List[str] = None,
                 folder_template: str = FOLDER_NAME_TEMPLATE):
        """Initialize the FileOrganizer with configuration.
        
        Args:
            source_path (Path): Directory path containing files to organize
            files_per_folder (int): Maximum number of files per output folder
            extensions (List[str], optional): Custom file extensions to process
            folder_template (str, optional): Template for naming output folders
        """
        self.source_path = source_path  # Source directory path
        self.files_per_folder = files_per_folder  # Files per folder capacity
        self.extensions = extensions or SUPPORTED_EXTENSIONS  # File extensions to process
        self.folder_template = folder_template  # Folder naming template
        self.logger = self._setup_logger()  # Setup logging instance
        
    def _setup_logger(self) -> logging.Logger:
        """Configure and return a logger instance for this organizer.
        
        Creates a logger with appropriate formatting and console output.
        Uses module-level name to avoid conflicts with other instances.
        
        Returns:
            logging.Logger: Configured logger with console handler
        """
        # Create logger with module name for identification
        logger = logging.getLogger(__name__)
        logger.setLevel(logging.INFO)  # Set logging level to INFO
        
        # Add console handler if not already present to avoid duplicates
        if not logger.handlers:
            handler = logging.StreamHandler()  # Create console output handler
            formatter = logging.Formatter('%(levelname)s: %(message)s')  # Simple format
            handler.setFormatter(formatter)  # Apply formatting
            logger.addHandler(handler)  # Add handler to logger
            
        return logger
    
    def validate_inputs(self) -> List[str]:
        """Validate the organizer configuration and source path.
        
        Checks that the source path exists, is a directory, and other basic
        validation requirements are met.
        
        Returns:
            List[str]: List of validation error messages (empty if valid)
        """
        errors = []  # Initialize error collection
        
        # Validate source path existence
        if not self.source_path.exists():
            errors.append(f"Source path does not exist: {self.source_path}")
        elif not self.source_path.is_dir():
            errors.append(f"Source path must be a directory: {self.source_path}")
            
        if self.files_per_folder <= 0:
            errors.append("Files per folder must be greater than 0")
            
        return errors
    
    def collect_files(self) -> List[Dict[str, Path]]:
        """Discover and collect all supported files from the source directory.
        
        Recursively walks through the source directory and collects all files
        with supported extensions. Returns a list of dictionaries containing
        file path and filename information.
        
        Returns:
            List[Dict[str, Path]]: List of file information dictionaries
            
        Raises:
            Exception: If directory scanning encounters an error
        """
        files = []  # Initialize file collection
        
        try:
            # Recursively walk through source directory
            for path, subdirs, filenames in os.walk(self.source_path):
                filenames.sort()  # Sort for consistent processing order
                
                # Process each file in current directory
                for filename in filenames:
                    # Check if file has supported extension
                    if any(filename.endswith(ext) for ext in self.extensions):
                        # Store file info with path and filename
                        files.append({'path': Path(path), 'file': filename})
        except Exception as e:
            self.logger.error(f"Error scanning directory {self.source_path}: {e}")
            raise  # Re-raise exception for caller to handle
            
        self.logger.info(f"Found {len(files)} files to organize")
        return files
    
    def create_folder(self, index: int) -> Path:
        """Create a numbered folder for file organization.
        
        Uses the folder template to generate a folder name and creates the
        directory if it doesn't exist.
        
        Args:
            index (int): Folder number for naming
            
        Returns:
            Path: Path to the created folder
            
        Raises:
            Exception: If folder creation fails
        """
        # Generate folder name using template
        folder_name = self.folder_template.format(index=index, count=self.files_per_folder)
        folder_path = self.source_path / folder_name
        
        try:
            # Create directory (exist_ok=True prevents errors if already exists)
            folder_path.mkdir(exist_ok=True)
            return folder_path
        except Exception as e:
            self.logger.error(f"Failed to create folder {folder_path}: {e}")
            raise  # Re-raise for caller to handle
    
    def move_file(self, file_info: Dict[str, Path], destination: Path) -> bool:
        """Move a single file to the specified destination folder.
        
        Handles the actual file move operation with error handling and logging.
        
        Args:
            file_info (Dict[str, Path]): Dictionary containing file path and filename
            destination (Path): Destination folder path
            
        Returns:
            bool: True if move was successful, False otherwise
        """
        # Construct full source and destination paths
        source_file = file_info['path'] / file_info['file']
        dest_file = destination / file_info['file']
        
        try:
            # Perform the file move operation
            shutil.move(str(source_file), str(dest_file))
            self.logger.info(f"Moved: {source_file} -> {dest_file}")
            return True
        except OSError as e:
            # Log error but don't raise - allow operation to continue
            self.logger.error(f"Failed to move {source_file} to {dest_file}: {e}")
            return False
    
    def organize_files(self) -> OrganizationResult:
        """Main method to organize files into numbered folders.
        
        Orchestrates the entire file organization process:
        1. Validates inputs
        2. Collects supported files
        3. Sorts files alphabetically
        4. Creates folders and moves files
        5. Returns operation results
        
        Returns:
            OrganizationResult: Object containing operation results and errors
        """
        # Validate configuration first
        errors = self.validate_inputs()
        if errors:
            return OrganizationResult(
                success=False,
                files_moved=0,
                files_failed=0,
                errors=errors,
                folders_created=0
            )
        
        try:
            # Collect all supported files from source directory
            files = self.collect_files()
            if not files:
                # No files to organize is not an error, but should be reported
                return OrganizationResult(
                    success=True,
                    files_moved=0,
                    files_failed=0,
                    errors=["No supported files found"],
                    folders_created=0
                )
            
            # Sort files alphabetically by filename
            files.sort(key=lambda x: x['file'])
            
            # Initialize counters and state variables
            files_moved = 0
            files_failed = 0
            folder_number = 1
            files_in_current_folder = 0
            current_folder = None
            folders_created = 0
            operation_errors = []
            
            # Process each file and organize into folders
            for file_info in files:
                # Create new folder when starting or when current folder is full
                if files_in_current_folder == 0:
                    current_folder = self.create_folder(folder_number)
                    folders_created += 1
                
                # Attempt to move file to current folder
                if self.move_file(file_info, current_folder):
                    files_moved += 1
                    files_in_current_folder += 1
                else:
                    files_failed += 1
                    operation_errors.append(f"Failed to move {file_info['file']}")
                
                # Move to next folder when current folder reaches capacity
                if files_in_current_folder >= self.files_per_folder:
                    folder_number += 1
                    files_in_current_folder = 0
            
            # Determine overall success based on failed operations
            success = files_failed == 0
            if not success:
                # Add summary error message at the beginning
                operation_errors.insert(0, f"{files_failed} files failed to move")
            
            return OrganizationResult(
                success=success,
                files_moved=files_moved,
                files_failed=files_failed,
                errors=operation_errors,
                folders_created=folders_created
            )
            
        except Exception as e:
            # Handle unexpected errors during organization
            self.logger.error(f"Unexpected error during organization: {e}")
            return OrganizationResult(
                success=False,
                files_moved=0,
                files_failed=0,
                errors=[f"Organization failed: {str(e)}"],
                folders_created=0
            )
