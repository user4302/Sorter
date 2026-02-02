"""
File type sorting strategy

Sorts files by file extension and groups them into file type categories.
"""

from typing import List, Dict, Any
from .base import SortingStrategy
from sorter.utils.constants import FILE_TYPE_CATEGORIES


class FileTypeStrategy(SortingStrategy):
    """Sorts files by file extension and groups them into file type categories."""
    
    def sort_files(self, files: List[Dict[str, Any]]) -> List[Dict[str, Any]]:
        """Sort files by file extension (alphabetically).
        
        Args:
            files: List of file information dictionaries
            
        Returns:
            Files sorted by file extension
        """
        return sorted(files, key=lambda x: x['ext'])
    
    def get_folder_name(self, files: List[Dict[str, Any]], index: int) -> str:
        """Generate file type-based folder name.
        
        Args:
            files: Files that will go in this folder
            index: Folder index (not used in file type strategy)
            
        Returns:
            File type category folder name
        """
        if not files:
            return "Unknown"
        
        # Get the extension from the first file in the group
        file_ext = files[0]['ext']
        
        # Find which file type category this extension belongs to
        for category_key, category_info in FILE_TYPE_CATEGORIES.items():
            if file_ext in category_info['extensions']:
                return category_info['name']
        
        return "Other Files"
    
    def group_files(self, sorted_files: List[Dict[str, Any]]) -> List[List[Dict[str, Any]]]:
        """Group sorted files by file type categories.
        
        Args:
            sorted_files: Files sorted by file extension
            
        Returns:
            List of file groups, where each group contains files of the same type category
        """
        type_groups = {}
        
        # Initialize groups for all file type categories
        for category_key in FILE_TYPE_CATEGORIES.keys():
            type_groups[category_key] = []
        
        # Group files by file type category
        for file_info in sorted_files:
            file_ext = file_info['ext']
            
            # Find which file type category this extension belongs to
            found_category = False
            for category_key, category_info in FILE_TYPE_CATEGORIES.items():
                if file_ext in category_info['extensions']:
                    type_groups[category_key].append(file_info)
                    found_category = True
                    break
            
            # If extension doesn't belong to any category, skip it
            if not found_category:
                continue
        
        # Convert to list, filtering out empty groups
        groups = []
        for category_key in sorted(FILE_TYPE_CATEGORIES.keys()):
            if type_groups[category_key]:
                groups.append(type_groups[category_key])
        
        return groups
    
    @property
    def name(self) -> str:
        """Return the human-readable name of this strategy."""
        return "File Type"
    
    @property
    def description(self) -> str:
        """Return a description of what this strategy does."""
        category_names = [cat['name'] for cat in FILE_TYPE_CATEGORIES.values()]
        return f"Sorts files by type and groups them into categories: {', '.join(category_names)}"
    
    def validate_config(self) -> bool:
        """File type strategy doesn't require specific configuration.
        
        Returns:
            True (always valid for file type strategy)
        """
        return True
    
    def get_required_config_keys(self) -> List[str]:
        """Return required configuration keys."""
        return []
    
    def get_optional_config_keys(self) -> List[str]:
        """Return optional configuration keys."""
        return []


__all__ = ['FileTypeStrategy']
