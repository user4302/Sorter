"""
Alphabetical sorting strategy

Sorts files alphabetically by filename and groups them into numbered folders.
"""

from typing import List, Dict, Any
from .base import SortingStrategy
from sorter.utils.constants import FOLDER_NAME_TEMPLATE


class AlphabeticalStrategy(SortingStrategy):
    """Sorts files alphabetically and groups them into numbered folders."""
    
    def __init__(self, config: Dict[str, Any] = None):
        """Initialize alphabetical sorting strategy.
        
        Args:
            config: Must contain 'files_per_folder' key
        """
        super().__init__(config)
        self.files_per_folder = config.get('files_per_folder', 10)
    
    def sort_files(self, files: List[Dict[str, Any]]) -> List[Dict[str, Any]]:
        """Sort files alphabetically by filename (case-insensitive).
        
        Args:
            files: List of file information dictionaries
            
        Returns:
            Files sorted alphabetically by filename
        """
        return sorted(files, key=lambda x: x['file'].lower())
    
    def get_folder_name(self, files: List[Dict[str, Any]], index: int) -> str:
        """Generate numbered folder name.
        
        Args:
            files: Files that will go in this folder
            index: Folder index number
            
        Returns:
            Folder name in format "X (Y Files)"
        """
        return FOLDER_NAME_TEMPLATE.format(index=index, count=self.files_per_folder)
    
    def group_files(self, sorted_files: List[Dict[str, Any]]) -> List[List[Dict[str, Any]]]:
        """Group sorted files into folders of specified size.
        
        Args:
            sorted_files: Files sorted alphabetically
            
        Returns:
            List of file groups, each containing up to files_per_folder files
        """
        groups = []
        for i in range(0, len(sorted_files), self.files_per_folder):
            group = sorted_files[i:i + self.files_per_folder]
            groups.append(group)
        return groups
    
    @property
    def name(self) -> str:
        """Return the human-readable name of this strategy."""
        return "Alphabetical"
    
    @property
    def description(self) -> str:
        """Return a description of what this strategy does."""
        return f"Sorts files alphabetically and groups them into folders of {self.files_per_folder} files each."
    
    def validate_config(self) -> bool:
        """Validate that files_per_folder is a positive integer.
        
        Returns:
            True if configuration is valid
        """
        try:
            files_per_folder = int(self.config.get('files_per_folder', 0))
            return files_per_folder > 0
        except (ValueError, TypeError):
            return False
    
    def get_required_config_keys(self) -> List[str]:
        """Return required configuration keys."""
        return ['files_per_folder']
    
    def get_optional_config_keys(self) -> List[str]:
        """Return optional configuration keys."""
        return []


__all__ = ['AlphabeticalStrategy']
