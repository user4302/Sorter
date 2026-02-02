"""
Date-based sorting strategy

Sorts files by modification date and organizes them into Year/Month/Day folder structure.
"""

from typing import List, Dict, Any
from datetime import datetime
from .base import SortingStrategy


class DateBasedStrategy(SortingStrategy):
    """Sorts files by modification date and groups them into date-based folder hierarchy."""
    
    def sort_files(self, files: List[Dict[str, Any]]) -> List[Dict[str, Any]]:
        """Sort files by modification date (oldest first).
        
        Args:
            files: List of file information dictionaries
            
        Returns:
            Files sorted by modification date (oldest first)
        """
        return sorted(files, key=lambda x: x['mod_time'])
    
    def get_folder_name(self, files: List[Dict[str, Any]], index: int) -> str:
        """Generate date-based folder name.
        
        For date-based strategy, this creates the full path structure.
        The index parameter is used to determine which part of the path to create.
        
        Args:
            files: Files that will go in this folder
            index: Folder index (not used in date-based strategy)
            
        Returns:
            Date-based folder name (Year, Month-Day, or Day)
        """
        if not files:
            return "Unknown"
        
        # Get the date from the first file in the group
        mod_time = files[0]['mod_time']
        year = mod_time.year
        month = mod_time.month
        day = mod_time.day
        
        # Month names for readable folder names
        month_names = ["January", "February", "March", "April", "May", "June",
                      "July", "August", "September", "October", "November", "December"]
        
        # Return the full date path as folder name
        return f"{year}/{month:02d}-{month_names[month-1]}/{day:02d}"
    
    def group_files(self, sorted_files: List[Dict[str, Any]]) -> List[List[Dict[str, Any]]]:
        """Group sorted files by date (Year/Month/Day).
        
        Args:
            sorted_files: Files sorted by modification date
            
        Returns:
            List of file groups, where each group contains files from the same day
        """
        date_groups = {}
        
        for file_info in sorted_files:
            mod_time = file_info['mod_time']
            date_key = (mod_time.year, mod_time.month, mod_time.day)
            
            if date_key not in date_groups:
                date_groups[date_key] = []
            date_groups[date_key].append(file_info)
        
        # Convert to list and sort by date
        groups = []
        for date_key in sorted(date_groups.keys()):
            groups.append(date_groups[date_key])
        
        return groups
    
    @property
    def name(self) -> str:
        """Return the human-readable name of this strategy."""
        return "Date-Based"
    
    @property
    def description(self) -> str:
        """Return a description of what this strategy does."""
        return "Sorts files by modification date and organizes them into Year/Month/Day folder structure."
    
    def validate_config(self) -> bool:
        """Date-based strategy doesn't require specific configuration.
        
        Returns:
            True (always valid for date-based strategy)
        """
        return True
    
    def get_required_config_keys(self) -> List[str]:
        """Return required configuration keys."""
        return []
    
    def get_optional_config_keys(self) -> List[str]:
        """Return optional configuration keys."""
        return []


__all__ = ['DateBasedStrategy']
