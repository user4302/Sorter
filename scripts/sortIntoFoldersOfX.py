import os.path
from os import path
import shutil
import sys
import logging
from pathlib import Path
from datetime import datetime

# Configuration constants for file organization
SUPPORTED_EXTENSIONS = ['.mp4', '.mkv']  # Video file extensions to process
FOLDER_NAME_TEMPLATE = "{index} ({count} Files)"  # Template for folder names
MAX_FILES_PER_FOLDER_WARNING = 1000  # Threshold for warning about large folder capacity

class FileOrganizer:
    """Main class for organizing files into numbered folders.
    
    This class handles the discovery, sorting, and organization of media files
    into numbered folders with specified capacity. Supports both alphabetical
    and date-based sorting modes.
    
    Attributes:
        SUPPORTED_EXTENSIONS: List of supported file extensions
        FOLDER_NAME_TEMPLATE: Template string for naming output folders
        MAX_FILES_PER_FOLDER_WARNING: Warning threshold for folder capacity
        SORT_ALPHABETICAL: Constant for alphabetical sorting mode
        SORT_BY_DATE: Constant for date-based sorting mode
    """
    
    # Configuration constants
    SUPPORTED_EXTENSIONS = ['.mp4', '.mkv']  # Video file extensions to process
    FOLDER_NAME_TEMPLATE = "{index} ({count} Files)"  # Template for folder names
    MAX_FILES_PER_FOLDER_WARNING = 1000  # Threshold for warning about large folder capacity
    
    # Sorting mode constants
    SORT_ALPHABETICAL = 'alphabetical'  # Sort files alphabetically by name
    SORT_BY_DATE = 'date'  # Sort files by modification time (oldest first)

    def __init__(self, source_path, files_per_folder, sort_mode=SORT_ALPHABETICAL):
        """Initialize the FileOrganizer with configuration.
        
        Args:
            source_path (Path): Directory path containing files to organize
            files_per_folder (int): Maximum number of files per output folder
            sort_mode (str): Sorting mode ('alphabetical' or 'date')
        """
        self.source_path = source_path
        self.files_per_folder = files_per_folder
        self.sort_mode = sort_mode
        
        # Runtime state variables
        self.file_counter = 0  # Counter for files in current folder
        self.folder_number = 1  # Current folder number for naming
        self.file_and_folder_list = []  # List of discovered files with metadata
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
        logger.setLevel(logging.INFO)
        
        # Add console handler if not already present
        if not logger.handlers:
            handler = logging.StreamHandler()
            formatter = logging.Formatter('%(levelname)s: %(message)s')
            handler.setFormatter(formatter)
            logger.addHandler(handler)
        
        return logger

    def get_files(self):
        """Discover and collect all supported files from the source directory.
        
        Recursively walks through the source directory and collects all files
        with supported extensions, along with their metadata including modification time.
        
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
                    if any(file.endswith(ext) for ext in SUPPORTED_EXTENSIONS):
                        file_path = Path(path) / file
                        
                        # Get file modification time for date sorting
                        mod_time = datetime.fromtimestamp(file_path.stat().st_mtime)
                        
                        # Store file info with metadata
                        self.file_and_folder_list.append({
                            'path': Path(path),  # Parent directory path
                            'file': file,  # Filename
                            'mod_time': mod_time  # Modification timestamp
                        })
            
            self.logger.info(f"Found {len(self.file_and_folder_list)} files to organize")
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
            self.file_and_folder_list.sort(key=lambda x: x['mod_time'])
            self.logger.debug("Sorted files by date (oldest to newest)")
        else:
            # Sort alphabetically by filename (default behavior)
            self.file_and_folder_list.sort(key=lambda k: k['file'])
            self.logger.debug("Sorted files alphabetically")

    def organize_files(self):
        """Organize the sorted files into numbered folders.
        
        Creates output folders with specified capacity and moves files into them.
        Handles errors and logging throughout the process.
        
        Returns:
            Result: Object containing organization results and errors
        """
        try:
            # Validate source path first
            if not self.source_path.exists():
                result = Result()
                result.success = False
                result.errors.append(f"Source path does not exist: {self.source_path}")
                return result
            elif not self.source_path.is_dir():
                result = Result()
                result.success = False
                result.errors.append(f"Source path must be a directory: {self.source_path}")
                return result
                
            self.get_files()
            self.sort_files()
            
            if not self.file_and_folder_list:
                self.logger.warning("No supported files found")
                result = Result()
                result.success = True  # No files to organize is not an error
                return result
            
            result = Result()
            for object in self.file_and_folder_list:
                new_directory = self.source_path / FileOrganizer.FOLDER_NAME_TEMPLATE.format(index=self.folder_number, count=self.files_per_folder)
                if not new_directory.exists():
                    try:
                        new_directory.mkdir()
                        result.folders_created += 1
                        self.logger.debug(f"Created folder: {new_directory}")
                    except Exception as e:
                        self.logger.error(f"Failed to create folder {new_directory}: {e}")
                        continue

                source_file = object['path'] / object['file']
                dest_file = new_directory / object['file']

                try:
                    shutil.move(str(source_file), str(dest_file))
                    print(f"MOVING:\t\t{source_file}\t=>\t{dest_file}")
                    self.logger.info(f"Moved: {source_file} -> {dest_file}")
                    result.files_moved += 1
                except OSError as e:
                    print(f"ERROR: Failed to move {source_file} to {dest_file}: {e}")
                    self.logger.error(f"Failed to move {source_file} to {dest_file}: {e}")
                    self.errors.append(f"Failed to move {source_file} to {dest_file}: {e}")
                    result.files_failed += 1

                self.file_counter += 1
                if self.file_counter == self.files_per_folder:
                    self.folder_number += 1
                    self.file_counter = 0

            result.success = len(self.errors) == 0
            result.errors.extend(self.errors)  # Copy errors to result
            self.logger.info(f"Organization complete. Success: {result.success}, Files moved: {result.files_moved}, Files failed: {result.files_failed}")
            return result
            
        except Exception as e:
            self.logger.error(f"Unexpected error during organization: {e}")
            result = Result()
            result.success = False
            result.errors.append(f"Organization failed: {str(e)}")
            return result

class Result:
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
        """Initialize Result with default values."""
        self.success = False  # Operation success status
        self.files_moved = 0  # Count of successfully moved files
        self.files_failed = 0  # Count of failed file moves
        self.folders_created = 0  # Count of created folders
        self.errors = []  # List of error messages

def get_user_input():
    """Collect and validate user input for file organization.
    
    Prompts the user for:
    1. Source directory path
    2. Number of files per folder
    3. Sorting mode (alphabetical or by date)
    
    Returns:
        tuple: (source_path, files_per_folder, sort_mode)
    """
    # Get source directory
    while True:
        source_input = input("Input the source folder path: ")
        if not source_input.strip():
            print('Path cannot be empty. Please enter a valid path')
            continue
        
        source_path = Path(source_input)
        if not source_path.exists():
            print('Invalid path, Please enter a valid path')
            continue
        elif not source_path.is_dir():
            print('Path must be a directory, not a file')
            continue
        else:
            break
    
    # Get files per folder
    while True:
        try:
            files_per_folder = int(input("Input number of files per folder: "))
            if files_per_folder <= 0:
                print("Number of files per folder must be greater than 0.")
                continue
            if files_per_folder > MAX_FILES_PER_FOLDER_WARNING:
                print("Warning: Large number of files per folder may be unwieldy. Continue? (y/n)")
                confirm = input().lower()
                if confirm != 'y':
                    continue
        except ValueError:
            print("Invalid input, only integers are allowed.")
            continue
        else:
            break
    
    # Get sorting mode
    while True:
        print("\nChoose sorting mode:")
        print("1. Alphabetical (default)")
        print("2. By date (oldest to newest)")
        sort_choice = input("Enter choice (1 or 2): ").strip()
        
        if sort_choice == "2":
            sort_mode = FileOrganizer.SORT_BY_DATE
            print("Files will be sorted by modification date (oldest to newest)")
            break
        elif sort_choice == "1" or sort_choice == "":
            sort_mode = FileOrganizer.SORT_ALPHABETICAL
            print("Files will be sorted alphabetically")
            break
        else:
            print("Invalid choice. Please enter 1 or 2.")
            continue
    
    return source_path, files_per_folder, sort_mode

def main():
    """Main entry point for the file organization application.
    
    Handles the overall program flow:
    1. Collects user input
    2. Creates FileOrganizer instance
    3. Executes file organization
    4. Displays results
    5. Handles exceptions and cleanup
    """
    try:
        print("=== Sort Into Folders Of X ===")
        source_path, files_per_folder, sort_mode = get_user_input()
        
        # Display operation summary
        sort_description = "by date (oldest to newest)" if sort_mode == FileOrganizer.SORT_BY_DATE else "alphabetically"
        print(f'\nMaking folders of {files_per_folder} files in {source_path}, sorted {sort_description}\n')
        
        # Create organizer and run organization
        organizer = FileOrganizer(source_path, files_per_folder, sort_mode)
        result = organizer.organize_files()
        
        # Display operation results
        if result.success:
            print(f"\n✅ SUCCESS!")
            print(f"Files moved: {result.files_moved}")
            print(f"Folders created: {result.folders_created}")
        else:
            print(f"\n❌ COMPLETED WITH ERRORS:")
            for error in organizer.errors:
                print(f"  - {error}")
        
        # Show warning if any files failed to move
        if result.files_failed > 0:
            print(f"\n⚠️  {result.files_failed} files failed to move")
            
    except KeyboardInterrupt:
        print("\n\nOperation cancelled by user.")
        sys.exit(1)
    except Exception as e:
        print(f"\nUnexpected error: {e}")
        sys.exit(1)
    
    print("\nDONE")
    input("Press any key to end.")

if __name__ == "__main__":
    main()