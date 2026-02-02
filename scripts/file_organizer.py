import os
import shutil
import logging
from pathlib import Path
from typing import List, Dict, Optional
from dataclasses import dataclass

# Configuration constants
SUPPORTED_EXTENSIONS = ['.mp4', '.mkv']
FOLDER_NAME_TEMPLATE = "{index} ({count} Files)"
MAX_FILES_PER_FOLDER_WARNING = 1000

@dataclass
class OrganizationResult:
    success: bool
    files_moved: int
    files_failed: int
    errors: List[str]
    folders_created: int

class FileOrganizer:
    def __init__(self, source_path: Path, files_per_folder: int, 
                 extensions: List[str] = None,
                 folder_template: str = FOLDER_NAME_TEMPLATE):
        self.source_path = source_path
        self.files_per_folder = files_per_folder
        self.extensions = extensions or SUPPORTED_EXTENSIONS
        self.folder_template = folder_template
        self.logger = self._setup_logger()
        
    def _setup_logger(self) -> logging.Logger:
        logger = logging.getLogger(__name__)
        logger.setLevel(logging.INFO)
        
        if not logger.handlers:
            handler = logging.StreamHandler()
            formatter = logging.Formatter('%(levelname)s: %(message)s')
            handler.setFormatter(formatter)
            logger.addHandler(handler)
            
        return logger
    
    def validate_inputs(self) -> List[str]:
        errors = []
        
        if not self.source_path.exists():
            errors.append(f"Source path does not exist: {self.source_path}")
        elif not self.source_path.is_dir():
            errors.append(f"Source path must be a directory: {self.source_path}")
            
        if self.files_per_folder <= 0:
            errors.append("Files per folder must be greater than 0")
            
        return errors
    
    def collect_files(self) -> List[Dict[str, Path]]:
        files = []
        try:
            for path, subdirs, filenames in os.walk(self.source_path):
                filenames.sort()
                for filename in filenames:
                    if any(filename.endswith(ext) for ext in self.extensions):
                        files.append({'path': Path(path), 'file': filename})
        except Exception as e:
            self.logger.error(f"Error scanning directory {self.source_path}: {e}")
            raise
            
        self.logger.info(f"Found {len(files)} files to organize")
        return files
    
    def create_folder(self, index: int) -> Path:
        folder_name = self.folder_template.format(index=index, count=self.files_per_folder)
        folder_path = self.source_path / folder_name
        
        try:
            folder_path.mkdir(exist_ok=True)
            return folder_path
        except Exception as e:
            self.logger.error(f"Failed to create folder {folder_path}: {e}")
            raise
    
    def move_file(self, file_info: Dict[str, Path], destination: Path) -> bool:
        source_file = file_info['path'] / file_info['file']
        dest_file = destination / file_info['file']
        
        try:
            shutil.move(str(source_file), str(dest_file))
            self.logger.info(f"Moved: {source_file} -> {dest_file}")
            return True
        except OSError as e:
            self.logger.error(f"Failed to move {source_file} to {dest_file}: {e}")
            return False
    
    def organize_files(self) -> OrganizationResult:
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
            files = self.collect_files()
            if not files:
                return OrganizationResult(
                    success=True,
                    files_moved=0,
                    files_failed=0,
                    errors=["No supported files found"],
                    folders_created=0
                )
            
            # Sort files alphabetically
            files.sort(key=lambda x: x['file'])
            
            files_moved = 0
            files_failed = 0
            folder_number = 1
            files_in_current_folder = 0
            current_folder = None
            folders_created = 0
            operation_errors = []
            
            for file_info in files:
                # Create new folder if needed
                if files_in_current_folder == 0:
                    current_folder = self.create_folder(folder_number)
                    folders_created += 1
                
                # Move file
                if self.move_file(file_info, current_folder):
                    files_moved += 1
                    files_in_current_folder += 1
                else:
                    files_failed += 1
                    operation_errors.append(f"Failed to move {file_info['file']}")
                
                # Move to next folder if current is full
                if files_in_current_folder >= self.files_per_folder:
                    folder_number += 1
                    files_in_current_folder = 0
            
            success = files_failed == 0
            if not success:
                operation_errors.insert(0, f"{files_failed} files failed to move")
            
            return OrganizationResult(
                success=success,
                files_moved=files_moved,
                files_failed=files_failed,
                errors=operation_errors,
                folders_created=folders_created
            )
            
        except Exception as e:
            self.logger.error(f"Unexpected error during organization: {e}")
            return OrganizationResult(
                success=False,
                files_moved=0,
                files_failed=0,
                errors=[f"Organization failed: {str(e)}"],
                folders_created=0
            )
