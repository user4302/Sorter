"""
Size-based sorting strategy

Sorts files by size and groups them into size categories.
"""

from typing import List, Dict, Any
from .base import SortingStrategy
from sorter.utils.constants import SIZE_CATEGORIES


class SizeBasedStrategy(SortingStrategy):
    """Sorts files by size and groups them into size-based categories."""
    
    def sort_files(self, files: List[Dict[str, Any]]) -> List[Dict[str, Any]]:
        """Sort files by size (smallest first).
        
        Args:
            files: List of file information dictionaries
            
        Returns:
            Files sorted by size (smallest first)
        """
        return sorted(files, key=lambda x: x['size'])
    
    def get_folder_name(self, files: List[Dict[str, Any]], index: int) -> str:
        """Generate size-based folder name.
        
        Args:
            files: Files that will go in this folder
            index: Folder index (not used in size-based strategy)
            
        Returns:
            Size category folder name
        """
        if not files:
            return "Unknown"
        
        # Get the size from the first file in the group
        file_size = files[0]['size']
        
        # Find the appropriate size category
        for category_key, category_info in SIZE_CATEGORIES.items():
            if file_size <= category_info['max_size']:
                return category_info['name']
        
        # If file is larger than all categories, use the largest category name
        return list(SIZE_CATEGORIES.values())[-1]['name']
    
    def group_files(self, sorted_files: List[Dict[str, Any]]) -> List[List[Dict[str, Any]]]:
        """Group sorted files by size categories.
        
        Args:
            sorted_files: Files sorted by size
            
        Returns:
            List of file groups, where each group contains files in the same size range
        """
        size_groups = {}
        
        # Initialize groups for all size categories
        for category_key in SIZE_CATEGORIES.keys():
            size_groups[category_key] = []
        
        # Group files by size category
        for file_info in sorted_files:
            file_size = file_info['size']
            
            # Find the appropriate size category
            for category_key, category_info in SIZE_CATEGORIES.items():
                if file_size <= category_info['max_size']:
                    size_groups[category_key].append(file_info)
                    break
            else:
                # If file is larger than all categories, put it in the largest category
                largest_key = list(SIZE_CATEGORIES.keys())[-1]
                size_groups[largest_key].append(file_info)
        
        # Convert to list, filtering out empty groups
        groups = []
        for category_key in sorted(SIZE_CATEGORIES.keys()):
            if size_groups[category_key]:
                groups.append(size_groups[category_key])
        
        return groups
    
    @property
    def name(self) -> str:
        """Return the human-readable name of this strategy."""
        return "Size-Based"
    
    @property
    def description(self) -> str:
        """Return a description of what this strategy does."""
        category_names = [cat['name'] for cat in SIZE_CATEGORIES.values()]
        return f"Sorts files by size and groups them into categories: {', '.join(category_names)}"
    
    def validate_config(self) -> bool:
        """Size-based strategy doesn't require specific configuration.
        
        Returns:
            True (always valid for size-based strategy)
        """
        return True
    
    def get_required_config_keys(self) -> List[str]:
        """Return required configuration keys."""
        return []
    
    def get_optional_config_keys(self) -> List[str]:
        """Return optional configuration keys."""
        return []


__all__ = ['SizeBasedStrategy']
