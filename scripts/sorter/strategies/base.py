"""
Base sorting strategy interface

Defines the abstract base class that all sorting strategies must implement.
"""

from abc import ABC, abstractmethod
from typing import List, Dict, Any
from pathlib import Path


class SortingStrategy(ABC):
    """Abstract base class for sorting strategies.
    
    All sorting strategies must inherit from this class and implement
    the required methods to define how files should be sorted and organized.
    """
    
    def __init__(self, config: Dict[str, Any] = None):
        """Initialize the sorting strategy with configuration.
        
        Args:
            config: Dictionary of configuration options specific to the strategy
        """
        self.config = config or {}
    
    @abstractmethod
    def sort_files(self, files: List[Dict[str, Any]]) -> List[Dict[str, Any]]:
        """Sort files according to the strategy's logic.
        
        Args:
            files: List of file information dictionaries
            
        Returns:
            Sorted list of file information dictionaries
        """
        pass
    
    @abstractmethod
    def get_folder_name(self, files: List[Dict[str, Any]], index: int) -> str:
        """Generate folder name for a group of files.
        
        Args:
            files: List of files that will go in this folder
            index: Folder index number
            
        Returns:
            Folder name string
        """
        pass
    
    @abstractmethod
    def group_files(self, sorted_files: List[Dict[str, Any]]) -> List[List[Dict[str, Any]]]:
        """Group sorted files into folders according to the strategy.
        
        Args:
            sorted_files: Files that have been sorted by sort_files()
            
        Returns:
            List of file groups, where each group represents one folder
        """
        pass
    
    @property
    @abstractmethod
    def name(self) -> str:
        """Return the human-readable name of this strategy."""
        pass
    
    @property
    @abstractmethod
    def description(self) -> str:
        """Return a description of what this strategy does."""
        pass
    
    def validate_config(self) -> bool:
        """Validate the strategy's configuration.
        
        Returns:
            True if configuration is valid, False otherwise
        """
        return True
    
    def get_required_config_keys(self) -> List[str]:
        """Return list of required configuration keys.
        
        Returns:
            List of configuration key names that must be present
        """
        return []
    
    def get_optional_config_keys(self) -> List[str]:
        """Return list of optional configuration keys.
        
        Returns:
            List of configuration key names that are optional
        """
        return []


__all__ = ['SortingStrategy']
