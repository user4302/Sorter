import os.path
from os import path
import shutil
import sys
import logging
from pathlib import Path

class FileOrganizer:
    SUPPORTED_EXTENSIONS = ['.mp4', '.mkv']
    FOLDER_NAME_TEMPLATE = "{index} ({count} Files)"
    MAX_FILES_PER_FOLDER_WARNING = 1000

    def __init__(self, source_path, files_per_folder):
        self.source_path = source_path
        self.files_per_folder = files_per_folder
        self.file_counter = 0
        self.folder_number = 1
        self.file_and_folder_list = []
        self.errors = []
        self.logger = self._setup_logger()
    
    def _setup_logger(self):
        logger = logging.getLogger(f"{__name__}.{id(self)}")
        logger.setLevel(logging.INFO)
        
        if not logger.handlers:
            handler = logging.StreamHandler()
            formatter = logging.Formatter('%(levelname)s: %(message)s')
            handler.setFormatter(formatter)
            logger.addHandler(handler)
        
        return logger

    def get_files(self):
        try:
            for path, subdirs, files in os.walk(self.source_path):
                files.sort()
                for file in files:
                    if any(file.endswith(ext) for ext in self.SUPPORTED_EXTENSIONS):
                        self.file_and_folder_list.append({'path': Path(path), 'file': file})
            self.logger.info(f"Found {len(self.file_and_folder_list)} files to organize")
        except Exception as e:
            self.logger.error(f"Error scanning directory {self.source_path}: {e}")
            raise

    def sort_files(self):
        self.file_and_folder_list.sort(key=lambda k: k['file'])
        self.logger.debug("Sorted files")

    def organize_files(self):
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
                new_directory = self.source_path / self.FOLDER_NAME_TEMPLATE.format(index=self.folder_number, count=self.files_per_folder)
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
    def __init__(self):
        self.success = False
        self.files_moved = 0
        self.files_failed = 0
        self.folders_created = 0
        self.errors = []

def get_user_input():
    """Get and validate user input"""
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
            if files_per_folder > 1000:
                print("Warning: Large number of files per folder may be unwieldy. Continue? (y/n)")
                confirm = input().lower()
                if confirm != 'y':
                    continue
        except ValueError:
            print("Invalid input, only integers are allowed.")
            continue
        else:
            break
    
    return source_path, files_per_folder

def main():
    try:
        print("=== Sort Into Folders Of X ===")
        source_path, files_per_folder = get_user_input()
        
        print(f'\nMaking folders of {files_per_folder} files in {source_path}\n')
        
        # Create organizer and run
        organizer = FileOrganizer(source_path, files_per_folder)
        result = organizer.organize_files()
        
        # Display results
        if result.success:
            print(f"\n✅ SUCCESS!")
            print(f"Files moved: {result.files_moved}")
            print(f"Folders created: {result.folders_created}")
        else:
            print(f"\n❌ COMPLETED WITH ERRORS:")
            for error in organizer.errors:
                print(f"  - {error}")
        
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